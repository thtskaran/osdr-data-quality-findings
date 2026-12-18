"""Lead's own check of the OSD-217 claim, independent of the checkers' code.
Leaf-only genes (photosynthesis) and root-only genes should separate real roots from real leaves by orders of
magnitude. Which of NASA's 12 columns are leaves, by NASA's own normalised counts?
Genes chosen from general knowledge of Arabidopsis: RBCS1A AT1G67090, LHCB1.1 AT1G29920, CAB1 AT1G29930,
LHCB2.1 AT2G05100 (green tissue); root: PRP3 AT3G62680 (root hair), EXPA7 AT1G12560 (root hair),
RHS19/PER? AT5G67400, LRX1 AT1G12040 (root hair)."""
import glob, pandas as pd, numpy as np
f = [x for x in glob.glob("data/OSD-217/*Normalized_Counts*.csv") if "rRNArm" not in x and "ERCC" not in x][0]
print("table:", f)
df = pd.read_csv(f, index_col=0)
leaf = {"RBCS1A":"AT1G67090","LHCB1.1":"AT1G29920","CAB1":"AT1G29930","LHCB2.1":"AT2G05100"}
root = {"PRP3":"AT3G62680","EXPA7":"AT1G12560","RHS19":"AT5G67400","LRX1":"AT1G12040"}
rows = []
for c in df.columns:
    L = np.mean([np.log2(df.loc[g, c] + 1) for g in leaf.values() if g in df.index])
    R = np.mean([np.log2(df.loc[g, c] + 1) for g in root.values() if g in df.index])
    rows.append((c, round(L, 1), round(R, 1), "LEAF" if L - R > 3 else "ROOT" if R - L > -6 and L < 12 else "?"))
out = pd.DataFrame(rows, columns=["NASA column", "leaf genes log2", "root genes log2", "organ by genes"])
out["organ by label"] = ["leaf" if "leaf" in c.lower() or "shoot" in c.lower() else "root" for c in out["NASA column"]]
out["group by label"] = ["FLT" if "FLT" in c else "GC" for c in out["NASA column"]]
print(out.to_string(index=False))
print("\nper gene (log2 normalised count):")
print(np.log2(df.loc[[g for g in list(leaf.values()) + list(root.values()) if g in df.index]] + 1).round(1).rename(index={v: k for k, v in {**leaf, **root}.items()}).T.to_string())
c = np.log2(df[(df.mean(axis=1) > 20)] + 1).corr()
print("\ncolumn-to-column correlation, min within the two gene-defined organ groups and max between them:")
g = dict(zip(out["NASA column"], out["organ by genes"]))
import itertools
w = [c.loc[a, b] for a, b in itertools.combinations(c.columns, 2) if g[a] == g[b]]; bt = [c.loc[a, b] for a, b in itertools.combinations(c.columns, 2) if g[a] != g[b]]
print("  within min %.3f | between max %.3f" % (min(w), max(bt)))
