"""One line per NASA row: NASA cells, then the archive cells, with long repeated cells replaced by legend codes.
Constant columns printed once. Nothing is dropped.
Usage: show3.py <tables_dir> <study>
"""
import csv
import sys

tdir, study = sys.argv[1], sys.argv[2]
csv.field_size_limit(10**9)
with open(f"{tdir}/{study}.csv", newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
cols = list(rows[0].keys())
const = [c for c in cols if len({r[c] for r in rows}) == 1]
vary = [c for c in cols if c not in const]
ARCH_PREFIX = ("geo_", "biosample_", "ena_")
arch = [c for c in vary if c.startswith(ARCH_PREFIX) or c in ("archive_records_found", "nasa_accessions_without_record")]
nasa = [c for c in vary if c not in arch]
SHORT = {"Factor Value[": "FV[", "Characteristics[": "CH[", "Characteristics [": "CH["}
def short(c):
    for k, v in SHORT.items():
        if c.startswith(k):
            return v + c[len(k):]
    return c
legend = {}
for c in vary:
    vals = [r[c].strip() for r in rows]
    distinct = sorted({v for v in vals if v})
    if distinct and len(distinct) <= max(2, len(rows) // 3) and max(len(v) for v in distinct) > 30:
        tag = "".join(ch for ch in short(c).upper() if ch.isalpha())[:5]
        legend[c] = {v: f"{tag}{i + 1}" for i, v in enumerate(distinct)}
print(f"== {study}: {len(rows)} rows")
print("-- constant columns:")
for c in const:
    if rows[0][c].strip():
        print(f"  {c} = {rows[0][c]}")
for c, m in legend.items():
    print(f"-- legend {c}:")
    for v, code in m.items():
        print(f"  {code} = {v}")
print("-- rows:")
for i, r in enumerate(rows, 1):
    title = r.get("geo_title", "").strip() or r.get("biosample_title", "").strip()
    def fmt(cs):
        out = []
        for c in cs:
            v = r[c].strip()
            if not v:
                continue
            if c in legend:
                v = legend[c][v]
            elif c in arch and c not in ("geo_title",) and len(title) > 8 and title in v and not (c == "biosample_title" and not r.get("geo_title", "").strip()):
                v = v.replace(title, "{T}")  # {T} = this row's archive title, verbatim
            out.append(f"{short(c)}={v}")
        return " ; ".join(out)
    print(f"[{i}] {fmt(nasa)}\n     >> {fmt(arch)}")
