"""D3 check 04: OSD-565. Pre-registered before running (../stated-before-running.md).
(1) Split test: time-course Q1 roots (3) v the 12 KFT A-D roots, against all 455 choices of 3 of the 15 samples
    in NASA's Roots Treatment 1 group (T1 = M1 count 3 v 12; T2 = correlation-distance statistic).
(2) Roots T1 v T2..T6 with reference pooled 15 / time-course Q1 only / every 3 of the 12 KFT (220; power control).
(3) Genes that separate the two sets completely, against 300 random 15/15 splits of the 30 root samples.
Only generation published by NASA for this study: GLDS-558_rna_seq_* (no GLbulkRNAseq files exist; live list checked).
"""
import sys, itertools
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

D = "data/OSD-565/"
cnt = d_lib.read_counts(D + "GLDS-558_rna_seq_RSEM_Unnormalized_Counts.csv")
st = pd.read_csv(D + "GLDS-558_rna_seq_SampleTable.csv", index_col=0)["condition"]
T1 = list(st[st == "Plant.Roots...Treatment.1...Not.Applicable"].index)
Q1 = ["GSM6604838", "GSM6604839", "GSM6604840"]
KFT = [x for x in T1 if x not in Q1]
roots = {k: list(st[st.str.startswith(f"Plant.Roots...Treatment.{k}")].index) for k in range(2, 7)}
print("T1", len(T1), "Q1", Q1, "KFT", KFT); print("other root groups", roots)
print("library sizes (M):", {c[-2:]: round(cnt[c].sum() / 1e6, 1) for c in cnt.columns})

de = pd.read_csv(D + "GLDS-558_rna_seq_differential_expression.csv",
                 usecols=lambda c: c.startswith("Adj.p.value_(Plant Roots & Treatment 1") and "Leaves" not in c)
print("\nNASA published genes Adj.p<0.05 (Roots T1 v ...):")
for c in de.columns:
    print(f"  {c[12:]}: {(de[c] < 0.05).sum()}")

# (1)
print("\n(1) Split test: every choice of 3 of the 15 Roots T1 samples v the other 12 (455 choices)")
lc = d_lib.top_var_logcpm(cnt, T1, 2000)
res = []
for s in itertools.combinations(T1, 3):
    rest = [x for x in T1 if x not in s]
    r = d_lib.m1(cnt, list(s), rest)
    res.append((tuple(sorted(s)) == tuple(sorted(Q1)), s, r["fdr05"], d_lib.t2_stat(lc, list(s), rest)))
dec = [x for x in res if x[0]][0]
oth = [x for x in res if not x[0]]
oth.sort(key=lambda x: -x[2])
print(f"  declared (time-course Q1 v KFT): M1 {dec[2]}, T2 {dec[3]:.4f}")
print(f"  rank by T1 {1 + sum(x[2] > dec[2] for x in oth)}/455; by T2 {1 + sum(x[3] > dec[3] for x in oth)}/455")
print("  five highest other choices by T1: " + "; ".join(f"{'+'.join(y[-2:] for y in x[1])}: {x[2]}" for x in oth[:5]))
print(f"  other choices T1 median {np.median([x[2] for x in oth]):.0f}, max {oth[0][2]}; T2 max {max(x[3] for x in oth):.4f}")

# (2)
print("\n(2) Roots T1 reference choices, M1 genes FDR<0.05; r = log2FC correlation with the pooled-reference result")
for k, grp in roots.items():
    pooled = d_lib.m1(cnt, T1, grp, return_table=True)
    q1 = d_lib.m1(cnt, Q1, grp, return_table=True)
    def rr(x):
        c = pooled["table"].index.intersection(x["table"].index)
        return np.corrcoef(pooled["table"].loc[c, "lfc"], x["table"].loc[c, "lfc"])[0, 1]
    pc = []
    for s in itertools.combinations(KFT, 3):
        o = d_lib.m1(cnt, list(s), grp, return_table=True)
        pc.append((o["fdr05"], rr(o)))
    n = np.array([x[0] for x in pc]); r_ = np.array([x[1] for x in pc])
    print(f"  T{k}: pooled 15 {pooled['fdr05']} ({pooled['fdr05_lfc1']}); time-course Q1 {q1['fdr05']} ({q1['fdr05_lfc1']}) "
          f"r {rr(q1):.3f}; any 3 KFT (220): genes {n.min()}-{n.max()} (median {np.median(n):.0f}), r {r_.min():.3f}-{r_.max():.3f}",
          flush=True)

# NASA log2fc v my pooled / Q1-only log2fc
print("\n    NASA Log2fc compared with my log2FC (pooled reference, Q1-only reference):")
lf = pd.read_csv(D + "GLDS-558_rna_seq_differential_expression.csv", index_col=0,
                 usecols=lambda c: c == "" or c.startswith("Unnamed") or (c.startswith("Log2fc_(Plant Roots & Treatment") and "Leaves" not in c))
for k, grp in roots.items():
    cands = [c for c in lf.columns if c.startswith(f"Log2fc_(Plant Roots & Treatment {k}") and "v(Plant Roots & Treatment 1" in c]
    if not cands:
        continue
    nasa = lf[cands[0]]
    pooled = d_lib.m1(cnt, T1, grp, return_table=True)["table"]["lfc"]
    q1 = d_lib.m1(cnt, Q1, grp, return_table=True)["table"]["lfc"]
    c1 = nasa.index.intersection(pooled.index); c2 = nasa.index.intersection(q1.index)
    print(f"    T{k}: r(NASA, my pooled) {np.corrcoef(nasa.loc[c1], pooled.loc[c1])[0, 1]:.3f}; "
          f"r(NASA, my Q1-only) {np.corrcoef(nasa.loc[c2], q1.loc[c2])[0, 1]:.3f}")

# (3) complete separation
print("\n(3) genes (mean count >= 20 over the 30 roots) higher in every sample of one set than in every sample of the other")
tc = Q1 + sum((roots[k] for k in (2, 3, 4, 5)), [])
ks = KFT + roots[6]
allr = tc + ks
x = cnt[allr]
x = x[x.mean(axis=1) >= 20]
lib = cnt[allr].sum(axis=0)
cpm = x / lib * 1e6
def nsep(a, b):
    A, B = cpm[a].to_numpy(), cpm[b].to_numpy()
    return int(((A.min(axis=1) > B.max(axis=1)) | (B.min(axis=1) > A.max(axis=1))).sum())
obs = nsep(tc, ks)
rng = np.random.default_rng(20261220)
null = []
for _ in range(300):
    p = list(rng.permutation(allr))
    null.append(nsep(p[:15], p[15:]))
print(f"  time-course roots (15) v KFT + plate roots (15): {obs} genes; 300 random 15/15 splits: max {max(null)}, median {np.median(null):.0f}")
for g in ("AT1G53480", "AT4G15242"):
    if g in cnt.index:
        print(f"  {g}: time-course " + ",".join(str(int(v)) for v in cnt.loc[g, tc]) + " | KFT+plate " + ",".join(str(int(v)) for v in cnt.loc[g, ks]))

# (4) M2
print("\n(4) M2 two-group")
for k in (2, 6):
    a = d_lib.m2(cnt, T1, roots[k]); b = d_lib.m2(cnt, Q1, roots[k])
    print(f"  T{k}: v pooled 15 {a['fdr05']} ({a['fdr05_lfc1']}); v Q1 only {b['fdr05']} ({b['fdr05_lfc1']})", flush=True)
print(f"  Q1 v KFT 12: {d_lib.m2(cnt, KFT, Q1)}")
