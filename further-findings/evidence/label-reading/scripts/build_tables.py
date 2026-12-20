# Build side-by-side label tables and header files. Reads NASA ISA tables and the archive records already on disk.
import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
import xml.etree.ElementTree as ET
SEP = " | "      # between attributes inside one cell
MULTI = " || "   # between records when NASA lists several of one archive for a sample

# ---------------- archive records ----------------
def parse_geo_file(path, into):
    cur = None
    for line in open(path, errors="replace"):
        line = line.rstrip("\n")
        if line.startswith("^SAMPLE"):
            cur = line.split("=", 1)[1].strip()
            if cur in into: cur = None; continue
            into[cur] = dict(title=[], source=[], organism=[], chars=[], desc=[], source2=[], chars2=[], org2=[])
        elif cur and line.startswith("!Sample_") and "=" in line:
            k, v = line[1:].split("=", 1); k = k.strip(); v = v.strip(); r = into[cur]
            if k == "Sample_title": r["title"].append(v)
            elif k == "Sample_source_name_ch1": r["source"].append(v)
            elif k == "Sample_source_name_ch2": r["source2"].append(v)
            elif k == "Sample_organism_ch1": r["organism"].append(v)
            elif k == "Sample_organism_ch2": r["org2"].append(v)
            elif k == "Sample_characteristics_ch1": r["chars"].append(v)
            elif k == "Sample_characteristics_ch2": r["chars2"].append(v)
            elif k == "Sample_description": r["desc"].append(v)
GEO = {}
for p in sorted(glob.glob(EXT + "/geo/GSE*.txt")) + sorted(glob.glob(EXT2 + "/geo/GSM*.txt")):
    if os.path.getsize(p): parse_geo_file(p, GEO)

BS = {}   # accession -> dict(title,name,organism,attrs,desc,admin)
ADMIN = ("INSDC", "External Id", "NCBI submission", "SRA accession", "BioSampleModel", "ENA ", "model", "package")
def is_admin(k): return k.startswith(ADMIN) or k in ("External Id",)
for p in sorted(glob.glob(EXT + "/geo/biosample_OSD-*.xml")) + sorted(glob.glob(EXT2 + "/biosample_ncbi/*.xml")):
    txt = open(p, "rb").read().decode("utf-8", "replace")
    for blk in re.findall(r"<BioSample .*?</BioSample>", txt, flags=re.S):
        try: bs = ET.fromstring(blk)
        except Exception: continue
        acc = bs.get("accession")
        if not acc or not acc.startswith("SAMN") or acc in BS: continue
        t = bs.find("./Description/Title"); par = bs.findall("./Description/Comment/Paragraph")
        o = bs.find("./Description/Organism"); nm = [i.text for i in bs.findall("./Ids/Id") if i.get("db_label") == "Sample name"]
        attrs, admin = [], []
        for a in bs.iter("Attribute"):
            if a.text is None: continue
            kv = (a.get("attribute_name") or a.get("harmonized_name") or "") + ": " + a.text
            (admin if is_admin(a.get("attribute_name") or "") else attrs).append(kv)
        BS[acc] = dict(title=t.text if t is not None else "", name=nm[0] if nm else "", organism=(o.get("taxonomy_name") or "") if o is not None else "",
                       attrs=attrs, desc=" ".join(x.text or "" for x in par), admin=admin)
def load_ebi(p):
    try: d = json.load(open(p))
    except Exception: return
    acc = d.get("accession")
    if not acc or acc in BS: return
    ch = d.get("characteristics", {}); attrs, admin = [], []
    for k, vs in ch.items():
        if k in ("title", "organism", "description", "sample name"): continue
        txt = "; ".join(v.get("text", "") + (" " + v.get("unit") if v.get("unit") else "") for v in vs)
        (admin if is_admin(k) else attrs).append(f"{k}: {txt}")
    g = lambda k: "; ".join(v.get("text", "") for v in ch.get(k, []))
    BS[acc] = dict(title=g("title"), name=d.get("name", "") if not g("sample name") else g("sample name"), organism=g("organism"), attrs=attrs, desc=g("description"), admin=admin)
for p in sorted(glob.glob(EXT + "/ebi_biosamples/*.json")) + sorted(glob.glob(EXT2 + "/biosample/*.json")): load_ebi(p)

ENA = {}      # any accession (run, exp, sample, secondary) -> list of dict rows
ENA_SAMPLE = {}
def rd_tsv(p):
    try: return list(csv.DictReader(open(p, errors="replace"), delimiter="\t"))
    except Exception: return []
for p in sorted(glob.glob(EXT + "/ena/OSD-*.tsv")):
    if "srx" in p: continue
    for r in rd_tsv(p):
        for k in ("run_accession", "experiment_accession", "sample_accession", "secondary_sample_accession"):
            if r.get(k): ENA.setdefault(r[k], []).append(r)
for p in sorted(glob.glob(EXT2 + "/ena/*.tsv")):
    base = os.path.basename(p)
    for r in rd_tsv(p):
        if base.startswith("sample") :
            for k in ("sample_accession", "secondary_sample_accession"):
                if r.get(k): ENA_SAMPLE[r[k]] = r
        else:
            for k in ("run_accession", "experiment_accession", "sample_accession", "secondary_sample_accession"):
                if r.get(k): ENA.setdefault(r[k], []).append(r)
for a_, rows in list(ENA.items()):  # attach sample records for descriptions
    pass
def ena_sample_rec(a_):
    return ENA_SAMPLE.get(a_)
print("archive records loaded: GEO", len(GEO), "BioSample", len(BS), "ENA keys", len(ENA), "ENA sample", len(ENA_SAMPLE), flush=True)

# ---------------- NASA side ----------------
PLANT = {"arabidopsis","allium","beta","brachypodium","brassica","capsicum","ceratopteris","citrus","cucumis","daucus","eruca","glycine","lactuca","lolium","marchantia","ocimum","petroselinum","raphanus","solanum","triticum","zinnia","oryza","zea","physcomitrella","physcomitrium","nicotiana","pisum","hordeum","medicago","populus","vigna","lemna","spinacia","helianthus","gossypium","sorghum","solanum"}
PLANT_WORDS = re.compile(r"arabidopsis|\bplants?\b|seedling|root|rice|wheat|lettuce|\bmoss\b|\bfern\b|brassica|tomato|pepper|radish|sprout", re.I)
def nasa_rows(n):
    """returns (colnames, rows) where rows are dicts; plus per-study factor info"""
    S, A = load_study(n)
    colnames = []; rows = []
    for fn, h, b in S:
        sc = col(h, "Sample Name"); src = col(h, "Source Name")
        # columns to carry
        spec = []  # (outname, idx, unit_idx)
        seen = collections.Counter()
        k = 0
        while k < len(h):
            c = h[k]
            kind = None
            if c.startswith("Factor Value"): kind = "F"
            elif c.startswith("Characteristics"): kind = "C"
            elif c.startswith("Parameter Value"): kind = "P"
            elif c.startswith("Comment"): kind = "M"
            if kind:
                j = k + 1
                while j < len(h) and h[j].startswith(("Term Source", "Term Accession")): j += 1
                u = j if j < len(h) and h[j] == "Unit" else None
                seen[c] += 1
                name = c if seen[c] == 1 else f"{c} #{seen[c]}"
                spec.append((kind, name, k, u))
            k += 1
        for r in b:
            row = dict(sample_name=r[sc[0]] if sc else "", source_name=r[src[0]] if src else "", nasa_sample_file=fn)
            row["_P"] = []; row["_M"] = []
            for kind, name, k, u in spec:
                v = r[k]
                if u is not None and v and r[u]: v = v + " " + r[u]
                if kind in ("F", "C"):
                    row[name] = v
                    if name not in colnames: colnames.append(name)
                elif kind == "P":
                    if v: row["_P"].append(f"{name[len('Parameter Value['):-1] if name.startswith('Parameter Value[') else name}: {v}")
                elif kind == "M":
                    if v: row["_M"].append(f"{name[len('Comment['):-1] if name.startswith('Comment[') else name}: {v}")
            rows.append(row)
    return colnames, rows

def join(vals, sep=SEP): return sep.join(v for v in vals if v)
def geo_cell(accs_):
    recs = [(a_, GEO[a_]) for a_ in accs_ if a_ in GEO]
    out = dict(geo_accession="", geo_title="", geo_source_name="", geo_organism="", geo_characteristics="", geo_description="")
    if not recs: return out, False
    multi = len(recs) > 1
    def f(fn):
        parts = []
        for a_, r in recs:
            t = fn(r)
            if t: parts.append((a_ + ": " if multi else "") + t)
        return MULTI.join(parts)
    out["geo_accession"] = MULTI.join(a for a, _ in recs)
    out["geo_title"] = f(lambda r: join(r["title"]))
    out["geo_source_name"] = f(lambda r: join(r["source"]) + ((" [channel 2: " + join(r["source2"]) + "]") if r["source2"] else ""))
    out["geo_organism"] = f(lambda r: join(r["organism"]) + ((" [channel 2: " + join(r["org2"]) + "]") if r["org2"] and r["org2"] != r["organism"] else ""))
    out["geo_characteristics"] = f(lambda r: join(r["chars"]) + ((" [channel 2: " + join(r["chars2"]) + "]") if r["chars2"] else ""))
    out["geo_description"] = f(lambda r: join(r["desc"]))
    return out, True
def bs_cell(accs_):
    recs = [(a_, BS[a_]) for a_ in accs_ if a_ in BS]
    out = dict(biosample_accession="", biosample_title="", biosample_sample_name="", biosample_organism="", biosample_attributes="", biosample_description="", biosample_admin_fields="")
    if not recs: return out, False
    multi = len(recs) > 1
    def f(fn):
        parts = []
        for a_, r in recs:
            t = fn(r)
            if t: parts.append((a_ + ": " if multi else "") + t)
        return MULTI.join(parts)
    out["biosample_accession"] = MULTI.join(a for a, _ in recs)
    out["biosample_title"] = f(lambda r: r["title"]); out["biosample_sample_name"] = f(lambda r: r["name"])
    out["biosample_organism"] = f(lambda r: r["organism"]); out["biosample_attributes"] = f(lambda r: join(r["attrs"]))
    out["biosample_description"] = f(lambda r: r["desc"]); out["biosample_admin_fields"] = f(lambda r: join(r["admin"]))
    return out, True
def ena_cell(accs_):
    rows = []
    for a_ in accs_:
        for r in ENA.get(a_, []) + ([ENA_SAMPLE[a_]] if a_ in ENA_SAMPLE else []):
            if r not in rows: rows.append(r)
    out = dict(ena_accessions="", ena_sample_accession="", ena_sample_title="", ena_sample_alias="", ena_experiment_title="", ena_experiment_alias="", ena_library_name="", ena_description="", ena_organism="")
    if not rows: return out, False
    def d(keys):
        vals = []
        for r in rows:
            for k in keys:
                v = (r.get(k) or "").strip()
                if v and v not in vals: vals.append(v)
        return MULTI.join(vals)
    out["ena_accessions"] = MULTI.join(sorted({r.get(k) for r in rows for k in ("run_accession", "experiment_accession") if r.get(k)} | {r.get("secondary_sample_accession") for r in rows if r.get("secondary_sample_accession")}))
    out["ena_sample_accession"] = d(["sample_accession"])
    out["ena_sample_title"] = d(["sample_title"]); out["ena_sample_alias"] = d(["sample_alias"])
    out["ena_experiment_title"] = d(["experiment_title"]); out["ena_experiment_alias"] = d(["experiment_alias", "run_alias"])
    out["ena_library_name"] = d(["library_name"])
    # sample description from the ENA sample record
    desc = []
    for r in rows:
        for k in (r.get("sample_accession"), r.get("secondary_sample_accession")):
            s = ENA_SAMPLE.get(k)
            if s and s.get("description") and s["description"] not in desc: desc.append(s["description"])
        if r.get("description") and r["description"] not in desc: desc.append(r["description"])
    out["ena_description"] = MULTI.join(desc)
    out["ena_organism"] = d(["scientific_name"])
    return out, True

def investigation(n):
    s, a, i = isa_files(n)
    info = dict(title="", assays=[], accession=[], factor_names=[])
    for p in i:
        for line in open(p, errors="replace"):
            parts = line.rstrip("\n").split("\t")
            k = parts[0].strip().strip('"')
            vals = [x.strip().strip('"') for x in parts[1:] if x.strip().strip('"')]
            if k == "Study Title" and vals and not info["title"]: info["title"] = vals[0]
            elif k == "Study Assay Measurement Type": info["meas"] = vals
            elif k == "Study Assay Technology Type": info["tech"] = vals
            elif k == "Comment[Data Source Accession]": info["accession"] += vals
            elif k == "Study Factor Name": info["factor_names"] = vals
    m, t = info.get("meas", []), info.get("tech", [])
    info["assays"] = [(m[k] if k < len(m) else "") + " / " + (t[k] if k < len(t) else "") for k in range(max(len(m), len(t)))]
    return info
ids = {r["study"]: r for r in csv.DictReader(open(ROOT + "/fourth-batch/checks/archive_ids.csv"))}

index = []; os.makedirs(LR + "/tables", exist_ok=True)
nosample = []
for n in studies():
    st = f"OSD-{n}"
    sa = sample_accessions(n)
    colnames, rows = nasa_rows(n)
    inv = investigation(n)
    if not rows:
        nosample.append(n); continue
    # organism
    S, A = load_study(n)
    orgs = collections.Counter()
    for fn, h, b in S:
        for k, c in enumerate(h):
            if c.lower() == "characteristics[organism]":
                for r in b:
                    if r[k]: orgs[r[k]] += 1
    out_rows = []; n_found = 0; n_listed = 0
    for r in rows:
        d = sa.get(r["sample_name"], {})
        if not d: continue
        n_listed += 1
        al = list(d)
        fam = collections.defaultdict(list)
        for a_ in al: fam[FAMILY[acc_type(a_)]].append(a_)
        ena_acc = fam["ena_sample"] + fam["ena_exp"] + fam["ena_run"]
        g, gf = geo_cell(fam["geo"]); e, ef = ena_cell(ena_acc)
        bs_acc, via = fam["biosample"], "listed by NASA"
        if not bs_acc and ef:
            bs_acc = [x for x in e["ena_sample_accession"].split(MULTI) if x in BS]; via = "mapped by ENA from the run, experiment or sample NASA lists"
        b_, bf = bs_cell(bs_acc)
        b_["biosample_found_via"] = via if bf else ""
        row = dict(study=st, sample_name=r["sample_name"], source_name=r["source_name"], nasa_sample_file=r["nasa_sample_file"])
        for c in colnames: row[c] = r.get(c, "")
        row["nasa_parameters"] = join(r["_P"], "; "); row["nasa_comments"] = join(r["_M"], "; ")
        row["nasa_archive_accessions"] = "; ".join(f"{a_} ({d[a_]})" for a_ in al)
        row["archive_records_found"] = ",".join(x for x, ok in (("geo", gf), ("biosample", bf), ("ena", ef)) if ok)
        miss = []
        for a_ in al:
            f_ = FAMILY[acc_type(a_)]
            okf = (a_ in GEO) if f_ == "geo" else (a_ in BS) if f_ == "biosample" else (a_ in ENA or a_ in ENA_SAMPLE)
            if not okf:
                why = "no record found"
                gp = EXT2 + f"/geo/{a_}.txt"
                if f_ == "geo" and os.path.exists(gp) and b"was deleted by the GEO staff" in open(gp, "rb").read(): why = "deleted by GEO staff"
                miss.append(f"{a_} ({why})")
        row["nasa_accessions_without_record"] = "; ".join(miss)
        row.update(g); row.update(b_); row.update(e)
        out_rows.append(row)
        if gf or bf or ef: n_found += 1
    # header file
    fcols = [c for c in colnames if c.startswith("Factor Value")]
    levels = collections.OrderedDict()
    for c in fcols: levels[c] = list(collections.OrderedDict.fromkeys(r.get(c, "") for r in rows if r.get(c, "") != ""))
    org_list = [f"{k} ({v})" for k, v in orgs.most_common()]
    plant = any(k.split()[0].lower() in PLANT for k in orgs if k.split())
    basis = "organism column"
    if not orgs or all(k.lower() in ("not applicable", "", "cellular organisms", "microbiota") for k in orgs):
        if PLANT_WORDS.search(inv["title"]): plant = True; basis = "title keyword (no usable organism column)"
        else: basis = "no usable organism column; title has no plant keyword"
    mixed = plant and any(k.split()[0].lower() not in PLANT for k in orgs if k.split())
    series = sorted(set(ids.get(st, {}).get("gse", "").split(";") + ids.get(st, {}).get("arrayexpress", "").split(";") + ids.get(st, {}).get("bioproject", "").split(";") + inv["accession"]) - {""})
    for r in out_rows:
        pass
    if n_found == 0:
        index.append(dict(study=st, organism="; ".join(k for k in orgs), is_plant="yes" if plant else "no", n_samples=len(rows), n_samples_with_archive_accession=n_listed, n_samples_with_archive_record=0, n_factors=len(fcols), table="", note=("accessions listed by NASA for %d samples, no archive record found" % n_listed) if n_listed else "no archive accession in the ISA sample or assay tables"))
        continue
    cols_out = list(out_rows[0].keys())
    with open(f"{LR}/tables/{st}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols_out, extrasaction="ignore"); w.writeheader(); w.writerows(out_rows)
    with open(f"{LR}/tables/{st}.txt", "w", encoding="utf-8") as f:
        f.write(f"study: {st}\ntitle: {inv['title']}\norganism: {'; '.join(org_list) or '(none recorded)'}\n")
        f.write("assay types: " + "; ".join(inv["assays"]) + "\n")
        f.write("archive series / project accessions: " + ("; ".join(series) or "(none found in the ISA files)") + "\n")
        f.write(f"samples in NASA sample table: {len(rows)}\nsamples with an archive accession listed by NASA: {n_listed}\nsamples with an archive record in this table: {n_found}\n")
        f.write(f"plant study: {'yes' if plant else 'no'}" + (" (mixed organisms)" if mixed else "") + f" [{basis}]\n")
        f.write("NASA factors (as in the ISA sample table) and distinct levels:\n")
        for c in fcols: f.write(f"  {c}: " + " ; ".join(levels[c]) + "\n")
        if not fcols: f.write("  (no Factor Value columns)\n")
    index.append(dict(study=st, organism="; ".join(k for k in orgs), is_plant="yes" if plant else "no", n_samples=len(rows), n_samples_with_archive_accession=n_listed, n_samples_with_archive_record=n_found, n_factors=len(fcols), table=f"tables/{st}.csv", note="mixed organisms" if mixed else ""))
json.dump(index, open(LR + "/scripts/_index_stage.json", "w"))
print("studies without sample table:", nosample)
print("tables written:", sum(1 for r in index if r["table"]), "studies listed with accessions but no record:", [r["study"] for r in index if not r["table"]])
