import sys, os, re, csv, glob, time, urllib.request, urllib.parse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
UA = "research-client/1.0"
GEO = ROOT + "/downloads"; ENA = ROOT + "/downloads"
def gsm_srx(path):
    d = {}; cur = None
    for line in open(path, errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"): cur = line.split("=")[1].strip()
        elif cur and line.startswith("!Sample_relation") and "SRA:" in line: d[cur] = line.split("term=")[1].strip()
    return d
ids = {r["study"]: r["gse"].split(";") for r in csv.DictReader(open(os.path.dirname(os.path.abspath(__file__)) + "/archive_ids.csv"))}
per = []; flags = []
for n in studies():
    st = f"OSD-{n}"
    qcs = [p for p in glob.glob(f"{DATA}/OSD-{n}/*qc_metrics*GL*.csv")]
    if not qcs: continue
    g2x = {}
    for g in ids.get(st, []):
        p = f"{GEO}/{g}.txt"
        if g and os.path.exists(p): g2x.update(gsm_srx(p))
    if not g2x: continue
    qh, qb = read_csv(qcs[0]); qd = {c: k for k, c in enumerate(qh)}
    if "sample" not in qd or "raw_total_sequences_f" not in qd: continue
    qc = {}
    for r in qb:
        try: qc[r[qd["sample"]]] = int(float(r[qd["raw_total_sequences_f"]]))
        except: pass
    S, A = load_study(n); idx = sample_index(S)
    s2g = {}
    for sn, lst in idx.items():
        for f, h, r in lst:
            for a_ in accs(" ".join(r)):
                if a_ in g2x: s2g[sn] = a_
    for rp in runsheets(n):
        h, b = read_csv(rp); hd = {c: k for k, c in enumerate(h)}
        for r in b:
            sn = r[hd["Sample Name"]]
            if sn not in s2g:
                for a_ in accs(" ".join(r)):
                    if a_ in g2x: s2g[sn] = a_
    names = [s for s in qc if s in s2g]
    if len(names) < 3: continue
    srx = sorted({g2x[s2g[s]] for s in names})
    p = f"{ENA}/{st}_reads_by_srx.tsv"
    if not os.path.exists(p):
        try:
            data = ""
            for i in range(0, len(srx), 80):
                q = " OR ".join("experiment_accession=" + s for s in srx[i:i+80])
                url = "https://www.ebi.ac.uk/ena/portal/api/search?result=read_run&fields=run_accession,experiment_accession,read_count&format=tsv&limit=0&query=" + urllib.parse.quote(q)
                time.sleep(0.4)
                t = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read().decode()
                data += t if i == 0 else "\n".join(t.split("\n")[1:])
            open(p, "w").write(data)
        except Exception as e:
            print("ERR", st, repr(e)[:80], flush=True); continue
    rc = collections.Counter()
    for l in open(p).read().splitlines()[1:]:
        c = l.split("\t")
        if len(c) >= 3 and c[2]: rc[c[1]] += int(c[2])
    rec = dict(study=st, samples=len(names), equal_own=0, equal_other=0, neither=0, ena_missing=0)
    byval = collections.defaultdict(list)
    for s in names: byval[rc.get(g2x[s2g[s]])].append(s)
    for s in names:
        e = rc.get(g2x[s2g[s]])
        if e is None: rec["ena_missing"] += 1; continue
        q = qc[s]
        # allow pairs vs reads: q equal to e or e/2
        if q == e or q * 2 == e or q == e * 2: rec["equal_own"] += 1; continue
        others = [x for x in names if x != s and rc.get(g2x[s2g[x]]) is not None and (qc[s] == rc[g2x[s2g[x]]] or qc[s] * 2 == rc[g2x[s2g[x]]] or qc[s] == rc[g2x[s2g[x]]] * 2)]
        if others:
            rec["equal_other"] += 1
            flags.append(dict(study=st, sample=s, gsm=s2g[s], nasa_qc_reads=q, archive_reads_for_this_gsm=e, nasa_reads_equal_archive_reads_of=";".join(f"{o}({s2g[o]})" for o in others[:3])))
        else: rec["neither"] += 1
    per.append(rec)
with open("readcount_per_study.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(per[0].keys())); w.writeheader(); w.writerows(per)
with open("readcount_flags.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","sample","gsm","nasa_qc_reads","archive_reads_for_this_gsm","nasa_reads_equal_archive_reads_of"]); w.writeheader(); w.writerows(flags)
print("studies", len(per), "samples", sum(r["samples"] for r in per), "own", sum(r["equal_own"] for r in per), "other", sum(r["equal_other"] for r in per), "neither", sum(r["neither"] for r in per), "studies with other", sum(r["equal_other"]>0 for r in per))
