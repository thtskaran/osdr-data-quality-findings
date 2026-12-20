import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
NV = ROOT
audit = {r["study"] for r in csv.DictReader(open(NV + "/fourth-batch/checks/archive_per_study.csv"))}
index = list(csv.DictReader(open(LR + "/index.csv")))
tabled = [r for r in index if r["table"]]
batch_of = {}
for i in (1, 2, 3, 4):
    for r in csv.DictReader(open(f"{LR}/batch_R{i}.csv")): batch_of[r["study"]] = f"R{i}"
for r in csv.DictReader(open(f"{LR}/batch_RP.csv")): batch_of[r["study"]] = "RP"
rows = tot_found = 0; found_by = collections.Counter(); new_studies = []
nofound = collections.Counter(); samples_listed = samples_not_listed = 0
per_study_nofound = {}
for r in tabled:
    t = list(csv.DictReader(open(f"{LR}/{r['table']}", newline="", encoding="utf-8")))
    rows += len(t)
    nf = [x for x in t if not x["archive_records_found"]]
    per_study_nofound[r["study"]] = len(nf)
    for x in t:
        for k in x["archive_records_found"].split(","):
            if k: found_by[k] += 1
    if r["study"] not in audit: new_studies.append(r["study"])
print("studies with tables", len(tabled), "rows", rows, "rows with a record", rows - sum(per_study_nofound.values()), "rows listed but no record", sum(per_study_nofound.values()))
print("rows by archive:", dict(found_by))
print("studies in the audit's 237 that now have table:", sum(1 for r in tabled if r["study"] in audit), "; new:", len(new_studies))
print("studies whose tables have rows without record:", {k: v for k, v in per_study_nofound.items() if v})
print("samples without accession in tabled studies:", sum(int(r["n_samples"]) - int(r["n_samples_with_archive_accession"]) for r in tabled))
print("studies without any accession:", sum(1 for r in index if not r["table"] and "no archive accession" in r["note"]), "; listed but no record:", [r["study"] for r in index if not r["table"] and "no archive accession" not in r["note"]])
print("plant:", sum(1 for r in tabled if r["is_plant"] == "yes"))
print("tabled studies with factors 0:", [r["study"] for r in tabled if r["n_factors"] == "0"])
print("new study list", new_studies)
# fetched files
print("GSM files", len(glob.glob(EXT2 + "/geo/GSM*.txt")), "empty", sum(1 for p in glob.glob(EXT2 + "/geo/GSM*.txt") if os.path.getsize(p) == 0))
