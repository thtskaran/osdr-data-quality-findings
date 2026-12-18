"""C03: match each NASA count column (one GEO sample, GSM) to the authors' own per-sample CPM columns
(X01_GC1.ROOT ... X12_FT3.LEAF) in their GEO supplementary DE tables, using every gene present in those tables.
Also: are the authors' organ labels internally consistent (organ markers / organ-split genes)?
Usage: scripts/pyrun.sh <this> <dir>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from markers import LEAF, ROOT
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
d = sys.argv[1]
au = []
for f in ["ROOTFT.vs.ROOTGC", "LEAFFT.vs.LEAFGC"]:
    t = pd.read_excel(f"{d}/GLDS-217_rna-seq_GSE95586_{f}_diff_exp.xlsx")
    t["table"] = f
    au.append(t)
au = pd.concat(au)
xcols = [c for c in au.columns if c.startswith("X") and c[1:3].isdigit()]
print("Authors' sample columns:", xcols)
A = au.drop_duplicates("GeneID").set_index("GeneID")[xcols].astype(float)
print("Distinct genes in authors' tables:", len(A))

raw = pd.read_csv(f"{d}/GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
cpm = raw / raw.sum() * 1e6
genes = A.index.intersection(cpm.index)
print("Genes shared with NASA table:", len(genes))
la = np.log2(A.loc[genes] + 1); ln = np.log2(cpm.loc[genes] + 1)
gsm = {c: c for c in raw.columns}
M = pd.DataFrame({x: [spearmanr(ln[c], la[x])[0] for c in raw.columns] for x in xcols},
                 index=[c.replace("Atha_Ws_", "") for c in raw.columns])
print("\nSpearman correlation, NASA column (rows) vs authors' sample (cols), log2(CPM+1) over shared genes")
print(M.round(3).to_string())
print("\nBest author match for each NASA column (and margin over second best):")
for r in M.index:
    s = M.loc[r].sort_values(ascending=False)
    print(f"  {r:16s} -> {s.index[0]:14s} rho={s.iloc[0]:.3f}  next {s.index[1]} {s.iloc[1]:.3f}")

# distance-based matching on gene-centred values (removes the shared gene-level baseline)
lac = la.sub(la.mean(1), axis=0); lnc = ln.sub(ln.mean(1), axis=0)
P = pd.DataFrame({x: [np.corrcoef(lnc[c], lac[x])[0, 1] for c in raw.columns] for x in xcols}, index=M.index)
print("\nPearson on gene-centred log2 values:")
print(P.round(3).to_string())
from scipy.optimize import linear_sum_assignment
ri, ci = linear_sum_assignment(-P.values)
print("\nOptimal one-to-one assignment (gene-centred Pearson):")
for i, j in zip(ri, ci):
    print(f"  {P.index[i]:16s} -> {P.columns[j]:14s} r={P.values[i, j]:.3f}")

# authors' organ labels: are their LEAF columns leaf-like? use markers present + NASA-derived organ-split genes
present = [g for g in list(LEAF) + list(ROOT) if g in A.index]
print("\nPanel markers present in authors' tables:", present)
if present:
    print(A.loc[present].round(1).to_string())
