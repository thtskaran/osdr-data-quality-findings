"""Compact view of one study table, grouped by the archive accession(s) NASA lists.
Constant columns are printed once; long repeated cells go to a legend with codes. For each accession group the
archive cells are printed once (they are identical within the group; a check flags any that are not), then one line
per NASA row with that row's NASA cells. Nothing is dropped.
Usage: show2.py <tables_dir> <study>
"""
import csv
import sys
from collections import OrderedDict

tdir, study = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
with open(f"{tdir}/{study}.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
for i, r in enumerate(rows, 1):
    r["_row"] = str(i)
cols = [c for c in rows[0].keys() if c != "_row"]
const = [c for c in cols if len({r[c] for r in rows}) == 1]
vary = [c for c in cols if c not in const]
ARCH_PREFIX = ("geo_", "biosample_", "ena_")
arch = [c for c in vary if c.startswith(ARCH_PREFIX) or c in ("archive_records_found", "nasa_accessions_without_record")]
nasa = [c for c in vary if c not in arch]
legend = {}
for c in vary:
    vals = [r[c].strip() for r in rows]
    distinct = sorted({v for v in vals if v})
    if distinct and len(distinct) <= max(1, len(rows) // 3) and max(len(v) for v in distinct) > 40:
        legend[c] = {v: f"{c[:4].upper()}{i + 1}" for i, v in enumerate(distinct)}
print(f"== {study}: {len(rows)} rows")
print("-- constant columns:")
for c in const:
    if rows[0][c].strip():
        print(f"  {c} = {rows[0][c]}")
for c, m in legend.items():
    print(f"-- legend {c}:")
    for v, code in m.items():
        print(f"  {code} = {v}")
groups = OrderedDict()
for r in rows:
    groups.setdefault(r.get("nasa_archive_accessions", ""), []).append(r)
print(f"-- {len(groups)} accession groups")
for key, rs in groups.items():
    print(f"\n### {key}  (rows {','.join(r['_row'] for r in rs)})")
    for c in arch:
        vs = {r[c].strip() for r in rs}
        if len(vs) > 1:
            print(f"  !! {c} differs within group: {vs}")
        v = rs[0][c].strip()
        if v:
            if c in legend:
                v = legend[c][v]
            print(f"  A.{c} = {v}")
    for r in rs:
        parts = []
        for c in nasa:
            v = r[c].strip()
            if not v or c == "nasa_archive_accessions":
                continue
            if c in legend:
                v = legend[c][v]
            parts.append(f"{c}={v}")
        print(f"  [{r['_row']}] " + " ; ".join(parts))
