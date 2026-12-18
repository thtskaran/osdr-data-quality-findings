"""C05: NASA's differential-expression table for OSD-217: DEG counts per contrast, consistency of group means
with the sample table, and comparison with the authors' DEG lists and the corrected sample identities.
Usage: scripts/pyrun.sh <this> <dir>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from markers import LEAF, ROOT
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
d = sys.argv[1]
de = pd.read_csv(f"{d}/GLDS-217_rna_seq_differential_expression.csv")
norm = pd.read_csv(f"{d}/GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
st = pd.read_csv(f"{d}/GLDS-217_rna_seq_SampleTable.csv", index_col=0)
print("DE table rows:", len(de), " genes in normalised table:", len(norm))
de = de.set_index("TAIR")
samples = list(st.index)
print("Sample columns in DE table identical to normalised table:",
      np.allclose(de[samples].values, norm.loc[de.index, samples].values, equal_nan=True))
print("Sample columns in DE table == normalised table + 1 (pseudocount):",
      np.allclose(de[samples].values, norm.loc[de.index, samples].values + 1, rtol=0, atol=1e-6))
# group means vs sample table
grp = {"leaf & Ground Control": "leaf...Ground.Control", "leaf & Space Flight": "leaf...Space.Flight",
       "root & Ground Control": "root...Ground.Control", "root & Space Flight": "root...Space.Flight"}
for g, cond in grp.items():
    cols = list(st.index[st.condition == cond])
    ok = np.allclose(de[f"Group.Mean_({g})"], de[cols].mean(axis=1), rtol=1e-6)
    print(f"  Group.Mean_({g}) == mean of sample-table columns {[c.replace('Atha_Ws_','') for c in cols]}: {ok}")

contr = [c[len("Adj.p.value_"):] for c in de.columns if c.startswith("Adj.p.value_")]
print("\nGenes with adjusted p < 0.05 (and also |log2FC| >= 1) per contrast (NASA labels):")
rows = []
for c in contr:
    p = de[f"Adj.p.value_{c}"]; lf = de[f"Log2fc_{c}"]
    rows.append((c, int((p < 0.05).sum()), int(((p < 0.05) & (lf.abs() >= 1)).sum()), int(p.notna().sum())))
    print(f"  {c:55s} padj<0.05: {rows[-1][1]:6d}   +|LFC|>=1: {rows[-1][2]:6d}   tested: {rows[-1][3]}")

# what each NASA contrast really compares, given the identities established in C03
true = {"root & Ground Control": "true GC root (GSM2516794-796)",
        "root & Space Flight": "true GC LEAF (GSM2516797-799)",
        "leaf & Ground Control": "true FLIGHT ROOT (GSM2516800-802)",
        "leaf & Space Flight": "true FLIGHT leaf (GSM2516803-805)"}
print("\nWhat NASA's labelled groups actually contain (from C03):")
for k, v in true.items(): print(f"  NASA '{k}' = {v}")

print("\nMarker log2FC in NASA's two 'flight vs ground' contrasts:")
for g, n in {**{k: LEAF[k] for k in list(LEAF)[:6]}, **{k: ROOT[k] for k in list(ROOT)[:6]}}.items():
    print(f"  {g} {n:12s} root FLTvGC {de.loc[g, 'Log2fc_(root & Space Flight)v(root & Ground Control)']:7.2f}"
          f"   leaf FLTvGC {de.loc[g, 'Log2fc_(leaf & Space Flight)v(leaf & Ground Control)']:7.2f}")

# authors' DEG lists
au = {}
for f, key in [("ROOTFT.vs.ROOTGC", "root"), ("LEAFFT.vs.LEAFGC", "leaf")]:
    t = pd.read_excel(f"{d}/GLDS-217_rna-seq_GSE95586_{f}_diff_exp.xlsx")
    au[key] = t
    print(f"\nAuthors' {f}: {len(t)} rows, {t.GeneID.nunique()} genes; Qval max {t.Qval.max():.3g}; "
          f"|logFC| min {t.logFC.abs().min():.2f}; up {int((t.logFC>0).sum())} down {int((t.logFC<0).sum())}")
# correct contrasts available in NASA's table under its wrong labels
corr_root = "(leaf & Ground Control)v(root & Ground Control)"   # true FT root vs true GC root
corr_leaf = "(leaf & Space Flight)v(root & Space Flight)"      # true FT leaf vs true GC leaf
for key, c in [("root", corr_root), ("leaf", corr_leaf)]:
    t = au[key].set_index("GeneID")
    sh = t.index.intersection(de.index)
    a = t.loc[sh, "logFC"].astype(float); b = de.loc[sh, f"Log2fc_{c}"]
    sig = de[f"Adj.p.value_{c}"]
    print(f"\n{key.upper()}: NASA contrast '{c}' (= true flight vs ground {key} under corrected identities)")
    print(f"  NASA padj<0.05: {(sig<0.05).sum()}   authors' DEGs: {len(t)}   authors' DEGs found in NASA table: {len(sh)}")
    print(f"  Pearson r of authors' logFC (FT vs GC) with NASA log2FC of this contrast: {np.corrcoef(a, b)[0,1]:.3f}; sign agreement {(np.sign(a)==np.sign(b)).mean()*100:.1f}%")
    print(f"  of authors' DEGs, NASA padj<0.05 in this contrast: {(sig.loc[sh]<0.05).sum()}")
    # and against NASA's own (mislabelled) flight contrast
    wc = f"({key} & Space Flight)v({key} & Ground Control)"
    b2 = de.loc[sh, f"Log2fc_{wc}"]
    print(f"  vs NASA's labelled '{wc}': r={np.corrcoef(a, b2)[0,1]:.3f}; sign agreement {(np.sign(a)==np.sign(b2)).mean()*100:.1f}%")
