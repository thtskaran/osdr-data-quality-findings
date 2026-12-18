"""C01: organ test on NASA's processed tables for OSD-217 (local copy of 17 Dec 2026).
Usage: scripts/pyrun.sh <this> <dir with GLDS-217 tables>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from markers import LEAF, ROOT, HK

d = sys.argv[1]
raw = pd.read_csv(f"{d}/GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
norm = pd.read_csv(f"{d}/GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
st = pd.read_csv(f"{d}/GLDS-217_rna_seq_SampleTable.csv", index_col=0)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)

print("Sample table:\n", st)
print("\nColumn order raw == sample table:", list(raw.columns) == list(st.index))
print("Column order norm == sample table:", list(norm.columns) == list(st.index))
print("\nGenes raw / norm:", raw.shape, norm.shape)
lib = raw.sum()
print("\nLibrary sizes (sum of raw counts):\n", lib.round(0).astype(int))

cpm = raw / lib * 1e6
short = {c: c.replace("Atha_Ws_", "") for c in raw.columns}

def panel(tbl, genes, name):
    sub = tbl.reindex(list(genes))
    sub.index = [f"{g} {genes[g]}" for g in genes]
    print(f"\n{name} (CPM from raw counts)")
    print(sub.rename(columns=short).round(1).to_string())

panel(cpm, LEAF, "LEAF markers"); panel(cpm, ROOT, "ROOT markers"); panel(cpm, HK, "HOUSEKEEPING")

lc = np.log2(cpm + 1)
score = lc.reindex(list(LEAF)).mean() - lc.reindex(list(ROOT)).mean()
print("\nOrgan score = mean log2(CPM+1) of leaf panel - mean of root panel")
out = pd.DataFrame({"label_organ": [c.split("_")[2] for c in raw.columns], "score": score.round(2),
                    "leaf_mean": lc.reindex(list(LEAF)).mean().round(2),
                    "root_mean": lc.reindex(list(ROOT)).mean().round(2),
                    "RBCS1A_cpm": cpm.loc["AT1G67090"].round(0), "LHCB1.3_cpm": cpm.loc["AT1G29930"].round(0)})
print(out.to_string())

# per-gene leaf/root ratio using labels
L = [c for c in raw.columns if "_leaf_" in c]; R = [c for c in raw.columns if "_root_" in c]
print("\nlog2 fold (labelled leaf mean / labelled root mean), CPM:")
for g, n in {**LEAF, **ROOT}.items():
    if g in cpm.index:
        print(f"  {g} {n:14s} {np.log2((cpm.loc[g, L].mean()+1)/(cpm.loc[g, R].mean()+1)):7.2f}")

# correlations
expr = lc[(cpm > 1).sum(axis=1) >= 3]
var = expr.var(axis=1).sort_values(ascending=False).index[:2000]
c = np.corrcoef(expr.loc[var].T.values)
print(f"\nPearson correlation, log2 CPM, top 2000 variable genes (of {len(expr)} expressed):")
print(pd.DataFrame(c, index=[short[x] for x in raw.columns], columns=[short[x][:10] for x in raw.columns]).round(3).to_string())
# PCA
X = expr.loc[var].T.values; X = X - X.mean(0)
u, s, vt = np.linalg.svd(X, full_matrices=False)
ve = s**2 / (s**2).sum()
print("\nPCA on top 2000 variable genes: variance explained", (ve[:4]*100).round(1))
print(pd.DataFrame(u[:, :3]*s[:3], index=[short[x] for x in raw.columns], columns=["PC1", "PC2", "PC3"]).round(1).to_string())

# raw vs norm consistency: ratio norm/raw per sample (size factors)
common = raw.index.intersection(norm.index)
r = (norm.loc[common] / raw.loc[common].replace(0, np.nan)).median()
print("\nMedian norm/raw ratio per column (DESeq2 size factor ~ 1/ratio):\n", r.round(4).to_string())
