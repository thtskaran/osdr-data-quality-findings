import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from isalib import *
rows = []
for n in studies():
    S, A = load_study(n)
    idx = sample_index(S)
    per = collections.defaultdict(set)   # family -> set of accessions in sample table rows
    for sn, lst in idx.items():
        for f, h, r in lst:
            for c, v in ident_cells(h, r, "sample"):
                for a_ in accs(v): per[acc_type(a_)].add(a_)
            for a_ in accs(sn): per[acc_type(a_)].add(a_)
    rows.append(dict(study=f"OSD-{n}", n_samples=len(idx), **{k: len(v) for k, v in per.items()}))
keys = sorted({k for r in rows for k in r if k not in ("study","n_samples")})
with open("acc_inventory.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["study","n_samples"]+keys, restval=0); w.writeheader(); w.writerows(rows)
for k in keys: print(k, sum(1 for r in rows if r.get(k)))
