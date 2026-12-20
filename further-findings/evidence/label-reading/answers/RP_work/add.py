"""Append one study's findings and its study row to RP.csv and RP_studies.csv.
Usage: add.py <answers_dir> <json_file>
json: {"study": "OSD-n", "rows_read": n, "verdict": "...", "remark": "...", "findings": [{...}, ...]}
"""
import csv
import json
import os
import sys

adir, jf = sys.argv[1], sys.argv[2]
FCOLS = ["study", "nasa_sample_name", "accession", "attribute", "nasa_value", "archive_value", "archive_field",
         "kind", "scope", "confidence", "note"]
SCOLS = ["study", "rows_read", "findings", "verdict", "remark"]
KINDS = {"contradiction", "missing_in_nasa", "archive_self_contradiction", "excluded_or_foreign_sample",
         "duplicate_accession", "pattern"}
CONF = {"sure", "probable", "guess"}
with open(jf, encoding="utf-8") as fh:
    d = json.load(fh)
fpath = os.path.join(adir, "RP.csv")
spath = os.path.join(adir, "RP_studies.csv")
with open(spath, newline="", encoding="utf-8") as fh:
    done = {r["study"] for r in csv.DictReader(fh)} if os.path.getsize(spath) else set()
if d["study"] in done:
    sys.exit(f"{d['study']} already in RP_studies.csv; nothing written")
for f in d["findings"]:
    f.setdefault("study", d["study"])
    assert f["kind"] in KINDS, f
    assert f["confidence"] in CONF, f
    assert set(f) <= set(FCOLS), set(f) - set(FCOLS)
with open(fpath, "a", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=FCOLS)
    for f in d["findings"]:
        w.writerow({c: f.get(c, "") for c in FCOLS})
with open(spath, "a", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerow([d["study"], d["rows_read"], len(d["findings"]), d["verdict"], d["remark"]])
print(f"{d['study']}: wrote {len(d['findings'])} findings")
