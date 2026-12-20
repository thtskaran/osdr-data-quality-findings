import sys, os, re, csv, glob, time, urllib.request, urllib.parse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
UA = "research-client/1.0"
D = ROOT + "/downloads"
# GEO
geo = {}; cur = None
for line in open(ROOT + "/downloads/GSE272168.txt", errors="replace"):
    line = line.rstrip("\n")
    if line.startswith("^SAMPLE"): cur = line.split("=")[1].strip(); geo[cur] = dict(chars=[])
    elif cur and "=" in line and line.startswith("!Sample_"):
        k, v = [x.strip() for x in line[8:].split("=", 1)]
        if k == "title": geo[cur]["title"] = v
        elif k == "relation" and v.startswith("SRA:"): geo[cur]["srx"] = v.split("term=")[1]
        elif k == "relation" and v.startswith("BioSample"): geo[cur]["samn"] = v.split("/")[-1]
        elif k.startswith("characteristics"): geo[cur]["chars"].append(v)
srx = sorted(g["srx"] for g in geo.values() if "srx" in g)
p = D + "/OSD-720_by_srx.tsv"
if not os.path.exists(p):
    q = " OR ".join("experiment_accession=" + s for s in srx)
    url = "https://www.ebi.ac.uk/ena/portal/api/search?result=read_run&fields=run_accession,experiment_accession,sample_accession,secondary_sample_accession,sample_alias,sample_title,read_count,base_count,fastq_bytes&format=tsv&limit=0&query=" + urllib.parse.quote(q)
    time.sleep(0.4)
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read())
ena = {}
for l in open(p).read().splitlines()[1:]:
    c = l.split("\t"); ena[c[1]] = dict(run=c[0], samn=c[2], srs=c[3], alias=c[4], title=c[5], reads=int(c[6] or 0), fq=c[8])
# NASA
rs = {}
h, b = read_csv(glob.glob(DATA + "/OSD-720/*runsheet*.csv")[0]); hd = {c: k for k, c in enumerate(h)}
for r in b: rs[r[hd["Sample Name"]]] = dict(f1=r[hd["read1_path"]].split("file=")[-1], sex=r[hd["Factor Value[Sex]"]], rad=r[hd["Factor Value[Ionizing Radiation]"]], time=r[hd["Factor Value[Time of Sample Collection After Treatment]"]], src=r[hd["Source Name"]])
qh, qb = read_csv(glob.glob(DATA + "/OSD-720/*qc_metrics*.csv")[0]); qd = {c: k for k, c in enumerate(qh)}
qc = {r[qd["sample"]]: dict(depth=int(float(r[qd["read_depth"]] or 0)), raw=int(float(r[qd["raw_total_sequences_f"]] or 0))) for r in qb}
S, A = load_study(720); idx = sample_index(S)
asy = {}
for af, ah, ab in A:
    if "rna" not in af.lower(): continue
    sc = col(ah, "Sample Name")[0]; fc = col(ah, "Raw Data File")[0]; dc = col(ah, "Parameter Value[Read Depth]")
    for r in ab: asy[r[sc]] = dict(file=r[fc], depth=int(float(r[dc[0]] or 0)) if dc and r[dc[0]] else None)
byreads = collections.defaultdict(list)
for g, e in ((g, ena[geo[g]["srx"]]) for g in geo if geo[g].get("srx") in ena): byreads[e["reads"]].append(g)
rows = []
for g in sorted(rs):
    e = ena.get(geo[g]["srx"], {}) if g in geo else {}
    f_srs = re.search(r"(SRS\d+)", rs[g]["f1"]); f_srs = f_srs.group(1) if f_srs else ""
    a_srs = re.search(r"(SRS\d+)", asy.get(g, {}).get("file", "")); a_srs = a_srs.group(1) if a_srs else ""
    # which GSM does the runsheet SRS belong to per ENA?
    owner = [gg for gg in geo if gg in ena_by_srs] if False else None
    rows.append(dict(gsm=g, geo_title=geo.get(g, {}).get("title", ""), geo_chars=" | ".join(geo.get(g, {}).get("chars", []))[:150], runsheet_srs=f_srs, assay_srs=a_srs,
        ena_srs_for_gsm=e.get("srs", ""), ena_run=e.get("run", ""), ena_reads=e.get("reads", ""), nasa_qc_raw_reads_f=qc.get(g, {}).get("raw", ""), nasa_assay_depth=asy.get(g, {}).get("depth", ""), nasa_qc_depth=qc.get(g, {}).get("depth", ""),
        runsheet_sex=rs[g]["sex"], runsheet_rad=rs[g]["rad"], runsheet_time=rs[g]["time"]))
srs_owner = {e["srs"]: [gg for gg in geo if geo[gg].get("srx") and ena.get(geo[gg]["srx"], {}).get("srs") == e["srs"]] for e in ena.values()}
for r in rows:
    r["srs_matches_archive"] = (r["runsheet_srs"] == r["ena_srs_for_gsm"])
    r["runsheet_vs_assay_same"] = (r["runsheet_srs"] == r["assay_srs"])
    r["reads_match_qc"] = (str(r["ena_reads"]) == str(r["nasa_qc_raw_reads_f"]))
    r["srs_owner_gsm"] = ";".join(srs_owner.get(r["runsheet_srs"], []))
with open("osd720_rows.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("rows", len(rows), "GEO samples", len(geo), "ENA runs", len(ena))
print("runsheet SRS = archive SRS for the GSM:", sum(r["srs_matches_archive"] for r in rows))
print("runsheet SRS = assay-table SRS:", sum(r["runsheet_vs_assay_same"] for r in rows))
print("ENA read_count = NASA QC raw reads:", sum(r["reads_match_qc"] for r in rows))
print("ENA read_count = NASA assay read depth:", sum(str(r["ena_reads"]) == str(r["nasa_assay_depth"]) for r in rows))
for r in rows:
    if not (r["srs_matches_archive"] and r["reads_match_qc"]): print(r["gsm"], r["runsheet_srs"], r["ena_srs_for_gsm"], r["srs_owner_gsm"], r["ena_reads"], r["nasa_qc_raw_reads_f"], r["runsheet_sex"], r["runsheet_rad"], r["runsheet_time"], "|", r["geo_title"], "|", r["geo_chars"][:70])
