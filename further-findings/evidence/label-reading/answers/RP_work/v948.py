"""Compact per-row view for OSD-948: NASA name/source/factors against archive title, characteristics and library.
Usage: v948.py <tables_dir>
"""
import csv
import sys

csv.field_size_limit(10**9)
with open(f"{sys.argv[1]}/OSD-948.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
other = set()
for i, r in enumerate(rows, 1):
    ch = r["geo_characteristics"].replace("genotype: Col-0, Wild Type | ", "").replace("treatment: ", "")
    desc = r["geo_description"]
    lib = desc.split(" | ")[0].replace("Library name: ", "")
    rest = " | ".join(desc.split(" | ")[1:])
    other.add(rest)
    print(f"[{i}] {r['sample_name']} {r['source_name']} | {r['Factor Value[Organism Part]']} | {r['Factor Value[Time]']} | "
          f"{r['Factor Value[suborbital space flight]']} | acc={r['nasa_archive_accessions']} || {r['geo_accession']} "
          f"{r['geo_title']} | src={r['geo_source_name']} | {ch} | lib={lib}")
print("-- distinct remainder of geo_description:")
for o in sorted(other):
    print("  ", o)
