"""For studies where archive cells hold several records ("GSMa: ... || GSMb: ..."), print per row the NASA factor
cells and, for each archive record, its title / source / characteristics / description. Records seen before are
printed once and then referred to by accession.
Usage: split.py <tables_dir> <study>
"""
import csv
import re
import sys

tdir, study = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
with open(f"{tdir}/{study}.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
FIELDS = ["geo_title", "geo_source_name", "geo_organism", "geo_characteristics", "geo_description"]
seen = {}
for i, r in enumerate(rows, 1):
    accs = [a.strip() for a in r["geo_accession"].split("||") if a.strip()]
    nasa = " ; ".join(f"{c}={r[c]}" for c in r if (c.startswith("Factor Value") or c in ("sample_name", "source_name", "nasa_archive_accessions")) and r[c].strip())
    print(f"[{i}] {nasa}")
    for a in accs:
        rec = {}
        for f in FIELDS:
            v = r.get(f, "")
            if len(accs) > 1:
                parts = [p.strip() for p in v.split(" || ")]
                hit = [p[len(a) + 2:] for p in parts if p.startswith(a + ": ")]
                v = hit[0] if hit else "(not found)"
            rec[f] = v.strip()
        key = tuple(rec.values())
        if a in seen and seen[a] == key:
            print(f"     >> {a}: (same record as printed above)")
        else:
            seen[a] = key
            print(f"     >> {a}: " + " ; ".join(f"{f}={v}" for f, v in rec.items() if v))
