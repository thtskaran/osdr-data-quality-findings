"""D3 check 01: OSD-38. Pre-registered before running (../stated-before-running.md).
Split test inside NASA's Ground Control & RNALater group; effect on flight v ground and LN2 v RNAlater;
NASA's own published counts beside. Inputs: NASA current-generation tables in data/OSD-38 (live sizes checked).
"""
import sys, itertools
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

D = "data/OSD-38/"
cnt = d_lib.read_counts(D + "GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
cols = list(cnt.columns)
FLT = [c for c in cols if "_FLT_" in c]
GC = [c for c in cols if "_GC_" in c]
RL = [c for c in cols if "_RNAlat_" in c]
LN = [c for c in cols if "_LN2_" in c]
G = GC + RL
print("FLT", FLT); print("GC", GC); print("RL", RL); print("LN2", LN)
print("library sizes (millions of counted reads):", {c[-5:]: round(cnt[c].sum() / 1e6, 1) for c in cols})

# NASA's published numbers
de = pd.read_csv(D + "GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv",
                 usecols=lambda c: c.startswith("Adj.p.value_") or c.startswith("Log2fc_"))
print("\nNASA published genes Adj.p<0.05 per contrast:")
for c in de.columns:
    if c.startswith("Adj.p.value_"):
        print(f"  {c[12:]}: {(de[c] < 0.05).sum()}")

# 1. split test inside G (10 unordered 3+3 splits)
print("\n1. Split test inside NASA's Ground Control & RNALater group (6 samples, 10 splits)")
lc = d_lib.top_var_logcpm(cnt, G, 2000)
res = []
seen = set()
for s in itertools.combinations(G, 3):
    rest = tuple(x for x in G if x not in s)
    key = frozenset([frozenset(s), frozenset(rest)])
    if key in seen:
        continue
    seen.add(key)
    r = d_lib.m1(cnt, list(s), list(rest))
    t2 = d_lib.t2_stat(lc, list(s), list(rest))
    lab = "+".join(x.split("_")[-1] for x in s) + " v " + "+".join(x.split("_")[-1] for x in rest)
    declared = set(s) in (set(GC), set(RL))
    res.append((lab, r["fdr05"], r["fdr05_lfc1"], t2, declared))
res.sort(key=lambda x: -x[1])
for lab, n, n1, t2, dec in res:
    print(f"  {'*' if dec else ' '} {lab:40s} M1 FDR<0.05 {n:6d} (|lfc|>=1 {n1:5d})  T2 {t2:.4f}")
rank1 = 1 + sum(1 for x in res if x[1] > [y for y in res if y[4]][0][1])
rank2 = 1 + sum(1 for x in res if x[3] > [y for y in res if y[4]][0][3])
decl = [y for y in res if y[4]][0]
others = [y for y in res if not y[4]]
print(f"  declared split rank by T1 {rank1}/10, by T2 {rank2}/10; T1 ratio to next highest "
      f"{decl[1] / max(1, max(o[1] for o in others)):.1f}; T2 next highest {max(o[3] for o in others):.4f}")

# 2. flight v ground with every 3-subset of G (20) and with all 6
print("\n2. Flight (3) v ground, M1, every choice of 3 of the 6 ground samples, and all 6")
full = d_lib.m1(cnt, G, FLT, return_table=True)
print(f"  FLT v all 6 (NASA grouping): {full['fdr05']} ({full['fdr05_lfc1']})")
rows = []
for s in itertools.combinations(G, 3):
    r = d_lib.m1(cnt, list(s), FLT, return_table=True)
    common = full["table"].index.intersection(r["table"].index)
    rr = np.corrcoef(full["table"].loc[common, "lfc"], r["table"].loc[common, "lfc"])[0, 1]
    nGC = sum(1 for x in s if x in GC)
    rows.append((nGC, "+".join(x.split("_")[-1] for x in s), r["fdr05"], r["fdr05_lfc1"], rr))
rows.sort()
for nGC, lab, n, n1, rr in rows:
    tag = "paper's controls" if nGC == 3 else ("RNAlater test only" if nGC == 0 else "")
    print(f"  GC in set {nGC}  {lab:22s} {n:6d} ({n1:5d})  r(lfc v NASA grouping) {rr:.3f}  {tag}")
oth = [x for x in rows if x[0] != 3]
print(f"  power-control range (the 19 other choices): {min(x[2] for x in oth)}-{max(x[2] for x in oth)}; "
      f"lowest r {min(x[4] for x in oth):.3f}")

# 3. LN2 contrast
print("\n3. LN2 (3) v ground RNAlater, M1")
for lab, ref in (("NASA grouping, all 6", G), ("preservative paper: rl only", RL), ("BRIC-20 GC only", GC)):
    r = d_lib.m1(cnt, ref, LN)
    print(f"  LN2 v {lab:28s} {r['fdr05']:6d} ({r['fdr05_lfc1']})")

# 4. M2 on the key comparisons
print("\n4. M2 (pydeseq2 two-group) on the key comparisons")
for lab, a, b in (("FLT v all 6", G, FLT), ("FLT v GC (paper)", GC, FLT), ("FLT v rl (power control)", RL, FLT),
                  ("rl v GC (declared split)", GC, RL), ("LN2 v rl (preservative paper)", RL, LN)):
    r = d_lib.m2(cnt, a, b)
    print(f"  {lab:32s} {r['fdr05']:6d} ({r['fdr05_lfc1']})", flush=True)

# 5. where the samples sit: PCA on all 12, top 2,000 variable genes
lc12 = d_lib.top_var_logcpm(cnt, cols, 2000)
X = lc12.to_numpy().T
X = X - X.mean(axis=0)
u, s, vt = np.linalg.svd(X, full_matrices=False)
pcs = u * s
ve = s ** 2 / np.sum(s ** 2)
print(f"\n5. PCA, all 12 samples: PC1 {ve[0]:.1%}, PC2 {ve[1]:.1%}")
for i, c in enumerate(cols):
    print(f"  {c:38s} PC1 {pcs[i, 0]:8.1f}  PC2 {pcs[i, 1]:8.1f}")
