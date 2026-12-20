"""Print an ISA-Tab table (study s_ or assay a_ file) compactly.
Constant columns are printed once; varying columns are printed per row.
Usage: isa_view.py <table.txt> [max_rows]"""
import sys
import csv

path = sys.argv[1]
maxrows = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
with open(path, newline='', encoding='utf-8', errors='replace') as fh:
    rows = list(csv.reader(fh, delimiter='\t'))
hdr = rows[0]
body = rows[1:]
print(f"# {path}\n# {len(body)} rows, {len(hdr)} columns")
const, vary = [], []
for j, h in enumerate(hdr):
    vals = set(r[j] if j < len(r) else '' for r in body)
    (const if len(vals) == 1 else vary).append(j)
print("## constant columns")
for j in const:
    v = body[0][j] if j < len(body[0]) else ''
    if v.strip():
        print(f"  [{j}] {hdr[j]} = {v}")
print("## varying columns")
print("\t".join(f"[{j}]{hdr[j]}" for j in vary))
for r in body[:maxrows]:
    print("\t".join(r[j] if j < len(r) else '' for j in vary))
