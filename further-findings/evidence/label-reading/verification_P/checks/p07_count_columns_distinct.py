"""Is any column of a processed count table a copy of another column (in particular of the column whose file name
was filled down the assay table)? Prints, for the named reference column, how many other columns are identical to
it and the range of Pearson r (log2 counts + 1) with it; and the number of identical column pairs overall.
python3 p07_count_columns_distinct.py <counts.csv> <reference column>"""
import sys
import numpy as np, pandas as pd

path, ref = sys.argv[1], sys.argv[2]
df = pd.read_csv(path, index_col=0)
print(f"{path}: {df.shape[0]} genes x {df.shape[1]} columns")
same = [c for c in df.columns if c != ref and df[c].equals(df[ref])]
print(f"columns identical to {ref}: {len(same)} {same}")
lg = np.log2(df + 1)
r = {c: np.corrcoef(lg[c], lg[ref])[0, 1] for c in df.columns if c != ref}
print(f"Pearson r with {ref} (log2): min {min(r.values()):.4f}, median {np.median(list(r.values())):.4f}, max {max(r.values()):.4f}")
cols = list(df.columns)
pairs = 0
h = {c: hash(df[c].values.tobytes()) for c in cols}
for i in range(len(cols)):
    for j in range(i + 1, len(cols)):
        if h[cols[i]] == h[cols[j]] and df[cols[i]].equals(df[cols[j]]):
            pairs += 1
            print("identical pair:", cols[i], cols[j])
print(f"identical column pairs among {len(cols)} columns: {pairs}")
