"""OSD-565: count genes at adjusted p < 0.05 in NASA's own differential expression table for every root contrast,
to see whether contrasts that involve the pooled 'Treatment 1' root group (main Q1 roots + KFT A-D tube sets) differ
from contrasts among the other root groups. Also: first two principal components of the 30 root samples
(log2 normalised counts, genes with mean >= 10), with each sample's set, to show any batch structure.
Reads only the needed columns of the DE table.
python3 p10_osd565_nasa_de.py <data/OSD-565 dir>"""
import sys, os
import numpy as np, pandas as pd

d = sys.argv[1]
de_path = os.path.join(d, "GLDS-558_rna_seq_differential_expression.csv")
hdr = pd.read_csv(de_path, nrows=0).columns
adj = [c for c in hdr if c.startswith("Adj.p.value_") and c.count("Plant Roots") == 2]
de = pd.read_csv(de_path, usecols=adj)
print("NASA DE table:", de_path, "rows:", len(de))
for c in adj:
    n = int((de[c] < 0.05).sum())
    print(f"{n:6d}  {c.replace('Adj.p.value_', '')}")

nc = pd.read_csv(os.path.join(d, "GLDS-558_rna_seq_Normalized_Counts.csv"), index_col=0)
sets = {
    "Q1R": ["GSM6604838", "GSM6604839", "GSM6604840"], "Q2R": ["GSM6604844", "GSM6604845", "GSM6604846"],
    "Q3R": ["GSM6604850", "GSM6604851", "GSM6604852"], "Q4R": ["GSM6604856", "GSM6604857", "GSM6604858"],
    "Q6R": ["GSM6604862", "GSM6604863", "GSM6604864"], "KFT_A": ["GSM6604865", "GSM6604866", "GSM6604867"],
    "KFT_B": ["GSM6604868", "GSM6604869", "GSM6604870"], "KFT_C": ["GSM6604871", "GSM6604872", "GSM6604873"],
    "KFT_D": ["GSM6604874", "GSM6604875", "GSM6604876"], "Q1P": ["GSM6604877", "GSM6604878", "GSM6604879"]}
cols = [c for v in sets.values() for c in v]
x = nc[cols]; x = x[x.mean(axis=1) >= 10]
lg = np.log2(x + 1)
z = lg.sub(lg.mean(axis=1), axis=0).T.values
u, s, vt = np.linalg.svd(z, full_matrices=False)
pcs = u[:, :2] * s[:2]
var = s ** 2 / (s ** 2).sum()
print(f"\nPCA of 30 root samples: PC1 {var[0]*100:.1f}% , PC2 {var[1]*100:.1f}% of variance")
lab = {c: k for k, v in sets.items() for c in v}
for i, c in enumerate(cols):
    print(f"{c} {lab[c]:6s} PC1 {pcs[i,0]:8.1f} PC2 {pcs[i,1]:8.1f}")
