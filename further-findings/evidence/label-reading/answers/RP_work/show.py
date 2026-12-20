"""Print one study table compactly.
Columns constant across all rows are printed once. Long cells that repeat across rows are printed once in a legend
and referred to by a code (e.g. nasa_parameters=P2). Everything else is printed per row.
Usage: show.py <tables_dir> <study> [start_row] [end_row]
"""
import csv
import sys

tdir, study = sys.argv[1], sys.argv[2]
start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
end = int(sys.argv[4]) if len(sys.argv) > 4 else None
csv.field_size_limit(10**9)
with open(f"{tdir}/{study}.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
cols = list(rows[0].keys()) if rows else []
const = [c for c in cols if len({r[c] for r in rows}) == 1]
vary = [c for c in cols if c not in const]
legend = {}
for c in vary:
    vals = [r[c].strip() for r in rows]
    distinct = sorted({v for v in vals if v})
    if distinct and len(distinct) <= max(1, len(rows) // 3) and max(len(v) for v in distinct) > 50:
        legend[c] = {v: f"{c[:4].upper()}{i + 1}" for i, v in enumerate(distinct)}
if start == 0:
    print(f"== {study}: {len(rows)} rows")
    print("-- constant columns (same in every row):")
    for c in const:
        if rows[0][c].strip():
            print(f"  {c} = {rows[0][c]}")
    print("-- varying columns:", ", ".join(vary))
    for c, m in legend.items():
        print(f"-- legend for {c}:")
        for v, code in m.items():
            print(f"  {code} = {v}")
for i, r in enumerate(rows[start:end], start=start + 1):
    print(f"\n[{i}]")
    for c in vary:
        v = r[c].strip()
        if v:
            if c in legend:
                v = legend[c][v]
            print(f"  {c} = {v}")
