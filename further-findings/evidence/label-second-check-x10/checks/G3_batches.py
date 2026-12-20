"""G3 exploratory (not pre-registered): batch structure across all root groups of OSD-565.

Same method as G3_groups.py: NASA normalized counts, log2(x+1), genes with mean >= 10 over the root samples;
for each pair of 3-sample groups, number of genes with |log2FC| >= 1 and Welch p <= 0.01, and centroid distance.
Also reports which sequencing run the first read of each sample came from (external/.../heads/read_headers.tsv).
"""
import itertools
import numpy as np
import pandas as pd
from scipy import stats

ROOT = "data/OSD-565/"
n = pd.read_csv(ROOT + "GLDS-558_rna_seq_Normalized_Counts.csv", index_col=0)
G = {"Q1 (time course)": ["GSM6604838", "GSM6604839", "GSM6604840"],
     "Q2": ["GSM6604844", "GSM6604845", "GSM6604846"],
     "Q3": ["GSM6604850", "GSM6604851", "GSM6604852"],
     "Q4": ["GSM6604856", "GSM6604857", "GSM6604858"],
     "C (clinostat)": ["GSM6604862", "GSM6604863", "GSM6604864"],
     "Q1A": ["GSM6604865", "GSM6604866", "GSM6604867"],
     "Q1B": ["GSM6604868", "GSM6604869", "GSM6604870"],
     "Q1C": ["GSM6604871", "GSM6604872", "GSM6604873"],
     "Q1D": ["GSM6604874", "GSM6604875", "GSM6604876"],
     "Q1P (plate)": ["GSM6604877", "GSM6604878", "GSM6604879"]}
allS = sum(G.values(), [])
L = np.log2(n[allS] + 1)
L = L[n[allS].mean(axis=1) >= 10]
print(f"genes kept: {len(L)}")
names = list(G)
Dm = pd.DataFrame(0, index=names, columns=names, dtype=int)
Cm = pd.DataFrame(0.0, index=names, columns=names)
for a, b in itertools.combinations(names, 2):
    x, y = L[G[a]], L[G[b]]
    lfc = x.mean(axis=1) - y.mean(axis=1)
    p = np.nan_to_num(stats.ttest_ind(x, y, axis=1, equal_var=False)[1], nan=1.0)
    Dm.loc[a, b] = Dm.loc[b, a] = int(((np.abs(lfc) >= 1) & (p <= 0.01)).sum())
    Cm.loc[a, b] = Cm.loc[b, a] = float(np.sqrt((lfc ** 2).sum()))
pd.set_option("display.width", 250)
print("\nGenes |log2FC|>=1 and Welch p<=0.01 between root groups:")
print(Dm.to_string())
print("\nCentroid distance between root groups:")
print(Cm.round(0).astype(int).to_string())
tc = ["Q1 (time course)", "Q2", "Q3", "Q4", "C (clinostat)"]
rp = ["Q1A", "Q1B", "Q1C", "Q1D", "Q1P (plate)"]
w1 = [Dm.loc[a, b] for a, b in itertools.combinations(tc, 2)]
w2 = [Dm.loc[a, b] for a, b in itertools.combinations(rp, 2)]
bt = [Dm.loc[a, b] for a in tc for b in rp]
print(f"\nWithin time-course set (Q1,Q2,Q3,Q4,C) pairs: median {np.median(w1):.0f}, range {min(w1)}-{max(w1)}")
print(f"Within reproducibility set (Q1A-D, Q1P) pairs: median {np.median(w2):.0f}, range {min(w2)}-{max(w2)}")
print(f"Between the two sets: median {np.median(bt):.0f}, range {min(bt)}-{max(bt)}")

# PCA of all 30 root samples
X = (L.T - L.T.mean(axis=0)).values
U, S, Vt = np.linalg.svd(X, full_matrices=False)
pcs = U * S
var = S ** 2 / (S ** 2).sum()
heads = pd.read_csv("downloads/read_headers.tsv",
                    sep="\t", header=None, names=["gsm", "title", "hdr"]).set_index("gsm")
heads.loc["GSM6604850", "hdr"] = "@SRR21742206.1 A00916:222:HFMJ2DSX3:2:1101:1669:1000/1"  # re-fetched, see G3.md
lab = {s: g for g, ss in G.items() for s in ss}
print(f"\nPCA of 30 root samples: PC1 {var[0]:.3f}, PC2 {var[1]:.3f}")
for i, s in enumerate(allS):
    fc = str(heads.loc[s, "hdr"]).split(" ")[1].split(":")[1:3] if s in heads.index else ["?", "?"]
    print(f"  {s} {lab[s]:18s} run {fc[0]:>4s} flowcell {fc[1]:10s} PC1 {pcs[i, 0]:8.1f} PC2 {pcs[i, 1]:8.1f}")
