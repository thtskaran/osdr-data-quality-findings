"""Check rows_read against the batch list and summarise findings by kind and confidence.
Usage: summary.py <label_reading_dir>
"""
import csv
import sys
from collections import Counter

d = sys.argv[1]
batch = {r["study"]: int(r["n_rows"]) for r in csv.DictReader(open(f"{d}/batch_RP.csv"))}
studies = list(csv.DictReader(open(f"{d}/answers/RP_studies.csv")))
for s in studies:
    if int(s["rows_read"]) != batch[s["study"]]:
        print("ROWS MISMATCH", s["study"], s["rows_read"], batch[s["study"]])
print("studies:", len(studies), "rows read:", sum(int(s["rows_read"]) for s in studies), "batch rows:", sum(batch.values()))
print("verdicts:", Counter(s["verdict"] for s in studies))
f = list(csv.DictReader(open(f"{d}/answers/RP.csv")))
print("findings:", len(f))
print("by kind:", Counter(r["kind"] for r in f))
print("by kind x confidence:")
for k, n in sorted(Counter((r["kind"], r["confidence"]) for r in f).items()):
    print("  ", k, n)
cnt = Counter(r["study"] for r in f)
for s in studies:
    if int(s["findings"]) != cnt.get(s["study"], 0):
        print("FINDINGS COUNT MISMATCH", s["study"])
print("sure non-benign rows:")
for r in f:
    if r["confidence"] == "sure" and not r["note"].startswith("Expected, not an error"):
        print("  ", r["study"], r["kind"], r["attribute"], r["scope"])
