"""TP01: OSD-38 (BRIC-20). Does NASA's 'Ground Control & RNALater' group mix the BRIC ground controls
(G2S1-3) with the separate RNAlater-preservative test (rl1-3), and what does that do to flight v ground?
Inputs: data/OSD-38/ current-generation (GLbulkRNAseq) files only."""
import itertools
import os
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib_de import read_table, welch_bh, deseq, n_sig

D = "data/OSD-38/"
st = pd.read_csv(D + "GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv", index_col=0)
print("SampleTable group sizes:")
print(st["condition"].value_counts().to_string())

norm = read_table(D + "GLDS-38_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")
raw = read_table(D + "GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
print("normalised table:", norm.shape, " RSEM table:", raw.shape)
FLT = [c for c in norm.columns if "_FLT_" in c]
GC = [c for c in norm.columns if "_GC_" in c]
RL = [c for c in norm.columns if "_RNAlat_" in c]
LN = [c for c in norm.columns if "_LN2_" in c]
print("FLT", FLT, "\nGC", GC, "\nRL", RL, "\nLN2", LN)

# 1. NASA's own DE table for the flight v ground contrast
con = "(Space Flight & RNALater)v(Ground Control & RNALater)"
de = pd.read_csv(D + "GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv", index_col=0,
                 usecols=["TAIR", "Log2fc_" + con, "Adj.p.value_" + con, "P.value_" + con])
de.columns = ["lfc", "p", "padj"]
de_n = de.rename(columns={"lfc": "nasa_lfc", "p": "nasa_p", "padj": "nasa_padj"})
print("\nNASA DE table, contrast", con)
print("  genes with Adj.p < 0.05:", int((de.padj < 0.05).sum()))
print("  genes with Adj.p < 0.05 and |log2FC| >= 1:", int(((de.padj < 0.05) & (de.lfc.abs() >= 1)).sum()))
print("  genes with Adj.p <= 0.05 and |log2FC| >= 1 (paper's rule):", int(((de.padj <= 0.05) & (de.lfc.abs() >= 1)).sum()))

# 2. Are rl1-3 distinguishable from G2S1-3? Correlations and PCA on log2(norm+1), genes mean >= 10
expr = norm[norm.mean(axis=1) >= 10]
L = np.log2(expr + 1)
cor = np.corrcoef(L.T.values)
cor = pd.DataFrame(cor, index=L.columns, columns=L.columns)
short = {c: c.replace("Atha_WT-Col-0_sl_", "") for c in L.columns}
print("\nPearson r on log2(norm+1), %d genes with mean >= 10:" % len(L))
print(cor.rename(index=short, columns=short).round(4).to_string())
def mean_block(a, b):
    v = [cor.loc[x, y] for x in a for y in b if x != y]
    return np.mean(v)
for na, a in [("FLT", FLT), ("GC", GC), ("RL", RL), ("LN2", LN)]:
    print("  mean r %s with: FLT %.4f  GC %.4f  RL %.4f  LN2 %.4f" % (
        na, mean_block(a, FLT), mean_block(a, GC), mean_block(a, RL), mean_block(a, LN)))
Lc = L.sub(L.mean(axis=1), axis=0)
u, s, vt = np.linalg.svd(Lc.values, full_matrices=False)
var = s ** 2 / np.sum(s ** 2)
pcs = pd.DataFrame(vt[:3].T * s[:3], index=[short[c] for c in L.columns], columns=["PC1", "PC2", "PC3"])
print("\nPCA (variance explained %.3f %.3f %.3f):" % tuple(var[:3]))
print(pcs.round(1).to_string())

MODE = sys.argv[1] if len(sys.argv) > 1 else "main"
if MODE == "null":
    # 4. Null: all 10 ways of splitting the six 'Ground Control & RNALater' samples into 3 + 3
    print("\n=== Null for 'are rl distinguishable from GC': every 3 v 3 split of the six samples ===")
    six = GC + RL
    seen = set()
    rows = []
    for a in itertools.combinations(six, 3):
        b = tuple(x for x in six if x not in a)
        key = frozenset([frozenset(a), frozenset(b)])
        if key in seen:
            continue
        seen.add(key)
        r = deseq(raw, list(a), list(b), "A", "B")
        w = welch_bh(norm, list(a), list(b))
        row = (" ".join(short[x] for x in a), " | ".join(short[x] for x in b), n_sig(r), n_sig(w))
        print("  ", row)
        rows.append(row)
    nul = pd.DataFrame(rows, columns=["group A", "group B", "DESeq2 padj<0.05", "Welch FDR<0.05"])
    print(nul.sort_values("DESeq2 padj<0.05", ascending=False).to_string(index=False))
    sys.exit(0)

# 3. Recompute flight v ground with and without rl1-3, two tests
print("\n=== Welch t-test, log2(norm+1), BH FDR < 0.05, genes mean >= 10 in compared samples ===")
w6 = welch_bh(norm, FLT, GC + RL)
w3 = welch_bh(norm, FLT, GC)
wr = welch_bh(norm, RL, GC)
print("  FLT v GC+RL (NASA's grouping, 3 v 6):", n_sig(w6), " of", len(w6))
print("  FLT v GC only (paper's grouping, 3 v 3):", n_sig(w3), " of", len(w3))
print("  RL v GC (3 v 3):", n_sig(wr), " of", len(wr))
print("  FLT v GC+RL with |lfc|>=1:", n_sig(w6, lfc_col="lfc", lfc_min=1), "; FLT v GC with |lfc|>=1:", n_sig(w3, lfc_col="lfc", lfc_min=1))

print("\n=== DESeq2 (pydeseq2) on RSEM counts ===")
d6 = deseq(raw, FLT, GC + RL, "FLT", "GC")
# validation against NASA's published contrast (same 9 samples)
j = d6.join(de_n, how="inner")
ok = j[["log2FoldChange", "nasa_lfc"]].dropna()
print("  VALIDATION: our FLT v GC+RL padj<0.05: %d ; NASA's table: %d ; Pearson r of log2FC with NASA's: %.4f (%d genes)" % (
    n_sig(d6), int((de.padj < 0.05).sum()), np.corrcoef(ok.iloc[:, 0], ok.iloc[:, 1])[0, 1], len(ok)))
sig_ours = set(d6.index[d6.padj < 0.05]); sig_nasa = set(de.index[de.padj < 0.05])
print("  overlap of significant sets: ours %d, NASA %d, both %d" % (len(sig_ours), len(sig_nasa), len(sig_ours & sig_nasa)))
d3 = deseq(raw, FLT, GC, "FLT", "GC")
dr = deseq(raw, RL, GC, "RL", "GC")
dl = deseq(raw, RL, LN, "RL", "LN")
print("  FLT v GC+RL (3 v 6): %d   with |log2FC|>=1: %d" % (n_sig(d6), n_sig(d6, lfc_col="log2FoldChange", lfc_min=1)))
print("  FLT v GC (3 v 3):    %d   with |log2FC|>=1: %d" % (n_sig(d3), n_sig(d3, lfc_col="log2FoldChange", lfc_min=1)))
print("  RL v GC (3 v 3):     %d   with |log2FC|>=1: %d" % (n_sig(dr), n_sig(dr, lfc_col="log2FoldChange", lfc_min=1)))
print("  RL v LN2 (3 v 3, the preservative paper's own comparison): %d   with |log2FC|>=1: %d" % (
    n_sig(dl), n_sig(dl, lfc_col="log2FoldChange", lfc_min=1)))
s6 = set(d6.index[d6.padj < 0.05]); s3 = set(d3.index[d3.padj < 0.05])
print("  significant in 3v6 only: %d ; in 3v3 only: %d ; in both: %d" % (len(s6 - s3), len(s3 - s6), len(s6 & s3)))
jj = d6[["log2FoldChange"]].join(d3[["log2FoldChange"]], lsuffix="_6", rsuffix="_3").dropna()
print("  Pearson r of log2FC, 3v6 against 3v3: %.4f" % np.corrcoef(jj.iloc[:, 0], jj.iloc[:, 1])[0, 1])
