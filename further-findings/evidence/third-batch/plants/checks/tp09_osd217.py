"""TP09: OSD-217 root/leaf libraries. Which organ does each of NASA's 12 columns look like?
Markers chosen independently of earlier checks: leaf = RBCS1A (AT1G67090), LHCB1.3/CAB1 (AT1G29920);
root (root-hair) = PRP3 (AT3G62680), EXPA7 (AT1G12560), COBL9 (AT5G49270), LRX1 (AT1G12040).
Negative/positive control: the columns whose labels are not in question (root GC, leaf FLT) must score as labelled.
Also: are any two columns duplicates?"""
import numpy as np
import pandas as pd

D = "data/OSD-217/"
n = pd.read_csv(D + "GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
leaf = ["AT1G67090", "AT1G29920"]
root = ["AT3G62680", "AT1G12560", "AT5G49270", "AT1G12040"]
L = np.log2(n + 1)
score = L.loc[leaf].mean() - L.loc[root].mean()
iso = pd.read_csv(D + "OSD-217_metadata_OSD-217-ISA/s_OSD-217.txt", sep="\t")
ctrl_root = score[[c for c in n.columns if "_root_GC_" in c]].mean()
ctrl_leaf = score[[c for c in n.columns if "_leaf_FLT_" in c]].mean()
thr = (ctrl_root + ctrl_leaf) / 2
print("leaf-minus-root marker score, log2 units; threshold = midpoint of the two control groups (root GC %.2f, leaf FLT %.2f) = %.2f" % (ctrl_root, ctrl_leaf, thr))
for c in n.columns:
    print("  %-26s label organ %-5s score %7.2f -> looks like %s" % (c, c.split("_")[2], score[c], "leaf" if score[c] > thr else "root"))
expr = L[n.mean(axis=1) >= 10]
cor = np.corrcoef(expr.T.values)
np.fill_diagonal(cor, np.nan)
print("\nhighest Pearson r between any two different columns: %.5f ; any identical columns: %s" % (
    np.nanmax(cor), any(n[a].equals(n[b]) for i, a in enumerate(n.columns) for b in n.columns[i + 1:])))
