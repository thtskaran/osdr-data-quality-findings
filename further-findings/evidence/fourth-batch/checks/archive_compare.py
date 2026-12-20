import sys, os, re, csv, math, collections, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
import xml.etree.ElementTree as ET
GEO = ROOT + "/downloads"
SYN = {"flt":"flight","flight":"flight","spaceflight":"flight","fl":"flight","gc":"ground","ground":"ground","gnd":"ground","viv":"vivarium","vivarium":"vivarium","bsl":"baseline","baseline":"baseline",
       "ctrl":"control","control":"control","cont":"control","controls":"control","larva":"larva","larvae":"larva","instar":"larva","ug":"microgravity","microgravity":"microgravity","0g":"microgravity",
       "1g":"1g","wt":"wildtype","wild":"wildtype","ko":"knockout","knockout":"knockout","null":"knockout","male":"male","female":"female","m":"male","f":"female","ag":"1g","mg":"microgravity","1g":"1g","ag1":"1g"}
STOP = {"rep","replicate","sample","samples","the","of","and","a","in","to","with","for","gsm","extract","group","not","applicable","na","nan","space","by","on","at","from","cell","cells","expression","data","rna","total","biological","tissue","whole"}
def toks(text):
    out = []
    text = re.sub(r"(?i)rep(licate)?[ _-]?\d+", " ", text)
    for t in re.split(r"[^A-Za-z0-9.]+", text.lower()):
        t = t.strip(".")
        if not t or t in STOP: continue
        if re.fullmatch(r"gsm\d+|sam\w+\d+|srr\d+|srx\d+|gse\d+|\d{5,}", t): continue
        m_ = re.fullmatch(r"([a-z]{2})\d", t)
        out.append(SYN.get(m_.group(1), t) if m_ and m_.group(1) in SYN else SYN.get(t, t))
    return set(out)
def parse_geo(path):
    d = {}; cur = None
    for line in open(path, errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=")[1].strip(); d[cur] = []
        elif cur and line.startswith("!Sample_") and "=" in line:
            k, v = line[1:].split("=", 1)
            if k.strip() in ("Sample_title", "Sample_source_name_ch1", "Sample_characteristics_ch1", "Sample_description", "Sample_source_name_ch2", "Sample_characteristics_ch2"):
                d[cur].append(v.strip())
    return d
def parse_bs(path):
    d = {}
    try:
        root = ET.fromstring(open(path, "rb").read().decode("utf-8", "replace").replace("<?xml version=\"1.0\" encoding=\"UTF-8\" ?>", "").join(["<root>", "</root>"]))
    except Exception:
        txt = open(path, "rb").read().decode("utf-8", "replace")
        blocks = re.findall(r"<BioSample .*?</BioSample>", txt, flags=re.S)
        root = ET.fromstring("<root>" + "".join(blocks) + "</root>")
    for bs in root.iter("BioSample"):
        acc = bs.get("accession")
        vals = []
        t = bs.find(".//Title")
        if t is not None and t.text: vals.append(t.text)
        for a in bs.iter("Attribute"):
            if a.text: vals.append((a.get("attribute_name") or "") + ": " + a.text)
        d[acc] = vals
    return d
def cos(a, b, idf):
    if not a or not b: return 0.0
    num = sum(idf.get(t, 1.0) ** 2 for t in a & b)
    na = math.sqrt(sum(idf.get(t, 1.0) ** 2 for t in a)); nb = math.sqrt(sum(idf.get(t, 1.0) ** 2 for t in b))
    return num / (na * nb) if na and nb else 0.0
EBI_STUDIES = {}
for _n in studies():
    _S, _A = load_study(_n)
    for _f, _h, _b in _S:
        for _r in _b:
            for _a in accs(" ".join(_r)):
                if acc_type(_a) in ("SAMD", "SAMEA"): EBI_STUDIES.setdefault(_n, set()).add(_a)
    if _n in EBI_STUDIES: pass
ids = {r["study"]: r["gse"].split(";") for r in csv.DictReader(open(os.path.dirname(os.path.abspath(__file__)) + "/archive_ids.csv"))}
per_study = []; per_acc = []
for n in studies():
    st = f"OSD-{n}"
    arch = {}
    for g in ids.get(st, []):
        p = f"{GEO}/{g}.txt"
        if g and os.path.exists(p): arch.update(parse_geo(p))
    p = f"{GEO}/biosample_{st}.xml"
    if os.path.exists(p) and os.path.getsize(p): 
        try: arch.update({k: v for k, v in parse_bs(p).items() if k.startswith('SAMN')})
        except Exception as e: pass
    import json as _j
    for jp in glob.glob(ROOT + "/downloads/*.json"):
        pass
    if n in EBI_STUDIES:
        for a_ in EBI_STUDIES[n]:
            try:
                dd = _j.load(open(ROOT + f"/downloads/{a_}.json"))
                arch[a_] = [k + ": " + v[0]["text"] for k, v in dd["characteristics"].items() if k in ("title", "tissue", "organism part", "description", "treatment", "sex", "genotype", "strain", "age", "disease", "cell type", "gravity")] + [dd["name"]]
            except Exception: pass
    if not arch: continue
    S, A = load_study(n)
    idx = sample_index(S)
    # NASA tokens per sample name
    ntok = {}
    for sn, lst in idx.items():
        f, h, r = lst[0]
        t = toks(sn)
        for k, c in enumerate(h):
            if c.startswith(("Factor Value", "Characteristics", "Comment")) and r[k] and not c.startswith("Term"):
                if c.startswith("Comment") and len(r[k]) > 120: continue
                t |= toks(r[k])
        ntok[sn] = t
    # accession -> sample names (sample side, assay side)
    ss = collections.defaultdict(set); sa = collections.defaultdict(set)
    for sn, lst in idx.items():
        for f, h, r in lst:
            for c, v in ident_cells(h, r, "sample"):
                for a_ in accs(v):
                    if a_ in arch: ss[a_].add(sn)
            for a_ in accs(sn):
                if a_ in arch: ss[a_].add(sn)
    for af, ah, ab in A:
        sc = col(ah, "Sample Name")
        if not sc: continue
        for r in ab:
            for c, v in ident_cells(ah, r, "assay"):
                if c in ("Raw Data File", "Derived Data File", "Array Data File", "Derived Array Data File") or True:
                    for a_ in accs(v):
                        if a_ in arch: sa[a_].add(r[sc[0]])
    gtok = {a_: toks(" ; ".join(v)) for a_, v in arch.items()}
    df = collections.Counter()
    pool = list(ntok.values()) + [gtok[a_] for a_ in gtok if a_ in ss or a_ in sa]
    for t in pool:
        for x in t: df[x] += 1
    N = max(len(pool), 1)
    idf = {x: math.log(1 + N / c) for x, c in df.items()}
    # signatures of samples = tokens minus accession-ish; group samples by identical token set
    sig = {sn: frozenset(t) for sn, t in ntok.items()}
    rec = dict(study=st, archive_samples=len(arch), accessions_matched=0, informative=0, s_side_fits_best=0, assay_side_fits_best=0, assay_s_side_differ=0,
               assay_wrong_by_archive=0, sample_side_wrong_by_archive=0, other_group_fits_better=0)
    for a_ in sorted(set(ss) | set(sa)):
        S_s = ss.get(a_, set()); S_a = sa.get(a_, set())
        if not S_s and not S_a: continue
        rec["accessions_matched"] += 1
        sc_s = max((cos(gtok[a_], ntok[x], idf) for x in S_s if x in ntok), default=None)
        sc_a = max((cos(gtok[a_], ntok[x], idf) for x in S_a if x in ntok), default=None)
        allsc = {x: cos(gtok[a_], t, idf) for x, t in ntok.items()}
        best = max(allsc.values()) if allsc else 0
        own = sc_s if sc_s is not None else sc_a
        informative = best >= 0.15
        rec["informative"] += informative
        verdict = ""
        if S_s and S_a and S_s != S_a:
            rec["assay_s_side_differ"] += 1
            if sc_s is not None and sc_a is not None and informative:
                if sc_s > sc_a + 0.05: verdict = "archive agrees with sample table (assay side wrong)"; rec["assay_wrong_by_archive"] += 1
                elif sc_a > sc_s + 0.05: verdict = "archive agrees with assay table (sample table wrong)"; rec["sample_side_wrong_by_archive"] += 1
                else: verdict = "archive cannot separate"
            else: verdict = "archive not informative"
        elif informative and own is not None:
            ownset = S_s or S_a
            ownsig = {sig[x] for x in ownset if x in sig}
            better = [x for x, v in allsc.items() if v > own + 0.10 and sig[x] not in ownsig]
            if better:
                rec["other_group_fits_better"] += 1
                verdict = "other sample fits archive better: " + ";".join(sorted(better)[:3])
        if verdict:
            per_acc.append(dict(study=st, accession=a_, sample_side=";".join(sorted(S_s)), assay_side=";".join(sorted(S_a)),
                                cos_sample_side=None if sc_s is None else round(sc_s, 2), cos_assay_side=None if sc_a is None else round(sc_a, 2), best_cos=round(best, 2),
                                archive_text=" | ".join(arch[a_])[:200], verdict=verdict))
    per_study.append(rec)
with open("archive_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(per_study[0].keys())); w.writeheader(); w.writerows(per_study)
with open("archive_flags.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(per_acc[0].keys())); w.writeheader(); w.writerows(per_acc)
print("studies compared", len(per_study), "accessions", sum(r["accessions_matched"] for r in per_study), "informative", sum(r["informative"] for r in per_study))
print("studies with other_group_fits_better", sum(r["other_group_fits_better"]>0 for r in per_study))
