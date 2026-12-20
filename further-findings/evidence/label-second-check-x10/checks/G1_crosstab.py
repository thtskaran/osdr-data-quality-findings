"""G1 (OSD-301): cross-tabulate every source of the dry / CAAT label, row by row, keyed on the SRA run.

Inputs (all read-only):
  NASA ISA (local copy, identical to the live zip downloaded 2026-12-19):
    data/OSD-301/OSD-301_metadata_PRJNA606141-ISA/s_OSD-301.txt and a_OSD-301_...txt
  NASA second interface (live, 2026-12-19): downloads/biodata_factors.csv
  ENA run table for PRJNA606141 (live, 2026-12-19): downloads/ena_runs.tsv
  BioSample records SAMN14086239 / SAMN14086240: downloads/SAMN*.json
For each run it derives a dry/CAAT call from each field independently and reports agreements.
"""
import csv, json, re, sys
ROOT = "."
ISA = ROOT + "/data/OSD-301/OSD-301_metadata_PRJNA606141-ISA/"
X = ROOT + "/downloads"

def read_tsv(p):
    with open(p, newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    return rows[0], rows[1:]

sh, srows = read_tsv(ISA + "s_OSD-301.txt")
ah, arows = read_tsv(ISA + "a_OSD-301_transcription-profiling_rna-sequencing-(rna-seq)_Illumina.txt")
i_src, i_samp = sh.index("Source Name"), sh.index("Sample Name")
i_trt = sh.index("Factor Value[Treatment]")
i_flt = sh.index("Factor Value[Spaceflight]")
i_orig = sh.index("Comment[Original Submitted Sample Name]")
a_samp, a_ext, a_raw = ah.index("Sample Name"), ah.index("Extract Name"), ah.index("Raw Data File")
assay = {r[a_samp]: r for r in arows}

ena_h, ena = read_tsv(X + "ena_runs.tsv")
ena = {r[0]: dict(zip(ena_h, r)) for r in ena}
bio = {}
for s in ("SAMN14086239", "SAMN14086240"):
    d = json.load(open(X + s + ".json"))
    bio[s] = (d["name"], d["characteristics"]["age"][0]["text"])
api = {}
with open(X + "biodata_factors.csv", newline="") as f:
    for r in csv.DictReader(f):
        api[r["id.sample name"]] = r["study.factor value.treatment"]

def call_from_text(t):
    t = t.lower()
    if "nocaat" in t or "dry seed" in t or "_ds_" in t or t.endswith("dry_seed"):
        return "dry"
    if "caat" in t or "15d" in t:
        return "CAAT"
    if t == "dry":
        return "dry"
    return "?"

cols = ["run", "NASA Sample Name", "NASA Source Name", "NASA raw file", "NASA assay Extract", "ENA experiment title",
        "ENA library name", "BioSample alias / age", "NASA Factor Value[Treatment] (ISA)", "NASA treatment (biodata API)"]
print("\t".join(cols))
n = 0; disagree_factor = 0; disagree_other = 0
for r in srows:
    run = r[i_orig]
    a = assay[r[i_samp]]
    e = ena[run]
    b = bio[e["sample_accession"]]
    calls = {
        "sample": call_from_text(r[i_samp]),
        "source": call_from_text(r[i_src]),
        "file": call_from_text(a[a_raw].split(",")[0]),
        "ena_title": call_from_text(e["experiment_title"]),
        "ena_lib": call_from_text(e["library_name"]),
        "biosample": "CAAT" if "CAAT" in b[1] else "dry",
        "factor_isa": "dry" if r[i_trt].strip().lower() == "dry" else ("CAAT" if r[i_trt].strip() == "CAAT" else "?"),
        "factor_api": "dry" if api[r[i_samp]].strip().lower() == "dry" else "CAAT",
    }
    assert a[a_ext] == run, (a[a_ext], run)
    others = {k: v for k, v in calls.items() if not k.startswith("factor")}
    consensus = set(others.values())
    n += 1
    if len(consensus) != 1:
        disagree_other += 1
    c = consensus.pop() if len(consensus) == 1 else "MIXED"
    if calls["factor_isa"] != c:
        disagree_factor += 1
    print("\t".join([run, r[i_samp], r[i_src], a[a_raw].split(",")[0], a[a_ext], e["experiment_title"].split(": ")[1],
                     e["library_name"], f"{e['sample_accession']} {b[0]} age={b[1]}",
                     f"{r[i_trt]} (Spaceflight={r[i_flt]})", api[r[i_samp]]]))
    print("    calls:", calls, "-> consensus of non-factor fields:", c)
print()
print(f"rows: {n}; rows where the non-factor fields disagree among themselves: {disagree_other}; "
      f"rows where NASA's Treatment factor disagrees with the consensus: {disagree_factor}")
# Spaceflight factor vs titles, as a negative control on the same machinery
ok = 0
for r in srows:
    e = ena[r[i_orig]]["experiment_title"]
    want = "Space Flight" if "Space replicate" in e else ("Control" if "Earth-WS replicate" in e else "Ground Control")
    ok += (r[i_flt] == want)
print(f"negative control: NASA Spaceflight factor agrees with the ENA title's batch on {ok} of {len(srows)} rows")
# replicate numbering: ENA title replicate vs library name replicate
for run, e in sorted(ena.items()):
    t = re.search(r"replicate (\d)", e["experiment_title"]).group(1)
    l = re.search(r"rep(\d)", e["library_name"]).group(1)
    if t != l:
        print("replicate number differs between ENA title and library name:", run, e["experiment_title"], "|", e["library_name"])
