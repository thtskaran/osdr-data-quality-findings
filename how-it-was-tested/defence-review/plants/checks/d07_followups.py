"""D3 check 07: follow-ups (written 20 Dec after d04 and d05 results; deviations stated in ../stated-before-running.md).
(a) OSD-217: raw counts of the eight pre-registered markers; root-organ split test run on the six libraries that are
    NOT leaf by the rule (score < 2). DEVIATION: the pre-registered rule left two libraries 'undetermined' (scores
    -1.21 and -0.77, against +13 to +14 for leaves and -2.1 to -2.4 for undisputed roots).
(b) OSD-565: correlation of NASA's Log2fc (Roots T1 v T2..T6) with my M1 log2FC, pooled v Q1-only reference (the
    d04 lookup failed on the column name).
(c) OSD-321 (LP04): is the replicate the depositor did not use (GSM4486051, 055, 069, 072) an outlier in its group of
    five? For each group: mean (1 - r) distance of each sample to the other four (2,000 most variable genes).
"""
import sys, itertools
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

# (a)
D = "data/OSD-217/"
cnt = d_lib.read_counts(D + "GLDS-217_rna_seq_Unnormalized_Counts.csv")
M = {"RBCS1A": "AT1G67090", "LHCB2.1": "AT2G05070", "CA1": "AT3G01500", "LHCB3": "AT5G54270",
     "PRP3": "AT3G62680", "COBL9": "AT5G49270", "PHT1;1": "AT5G43350", "LRX1": "AT1G12040"}
print("(a) OSD-217 marker raw counts")
print(cnt.loc[list(M.values())].rename(index={v: k for k, v in M.items()}).T.to_string())
lg = np.log2(cnt + 1)
score = lg.loc[list(M.values())[:4]].mean() - lg.loc[list(M.values())[4:]].mean()
six = [c for c in cnt.columns if score[c] < 2]
disputed = [c for c in six if "leaf" in c]
print("non-leaf libraries:", six, "disputed:", disputed)
lc = d_lib.top_var_logcpm(cnt, six, 2000)
seen, res = set(), []
for s in itertools.combinations(six, 3):
    rest = [x for x in six if x not in s]
    key = frozenset([frozenset(s), frozenset(rest)])
    if key in seen:
        continue
    seen.add(key)
    r = d_lib.m1(cnt, list(s), rest)
    dec = set(s) == set(disputed) or set(rest) == set(disputed)
    res.append((dec, "+".join(x.replace("Atha_Ws_", "") for x in s), r["fdr05"], d_lib.t2_stat(lc, list(s), rest)))
res.sort(key=lambda x: -x[2])
for dec, lab, n, t2 in res:
    print(f"  {'*' if dec else ' '} {lab:50s} M1 {n:6d}  T2 {t2:.4f}")
d = [x for x in res if x[0]][0]; o = [x for x in res if not x[0]]
print(f"  declared rank T1 {1 + sum(x[2] > d[2] for x in o)}/10, T2 {1 + sum(x[3] > d[3] for x in o)}/10; next T1 {max(x[2] for x in o)}")
print(f"  M2 title-trio split (roots): {d_lib.m2(cnt, [x for x in six if x not in disputed], disputed)}", flush=True)

# (b)
D = "data/OSD-565/"
cnt = d_lib.read_counts(D + "GLDS-558_rna_seq_RSEM_Unnormalized_Counts.csv")
st = pd.read_csv(D + "GLDS-558_rna_seq_SampleTable.csv", index_col=0)["condition"]
T1 = list(st[st == "Plant.Roots...Treatment.1...Not.Applicable"].index)
Q1 = ["GSM6604838", "GSM6604839", "GSM6604840"]
de = pd.read_csv(D + "GLDS-558_rna_seq_differential_expression.csv", index_col="TAIR",
                 usecols=lambda c: c == "TAIR" or (c.startswith("Log2fc_(Plant Roots & Treatment") and "Leaves" not in c))
print("\n(b) OSD-565: r(NASA Log2fc, my M1 log2FC)")
for k in range(2, 7):
    grp = list(st[st.str.startswith(f"Plant.Roots...Treatment.{k}")].index)
    col = [c for c in de.columns if c.startswith(f"Log2fc_(Plant Roots & Treatment {k}") and "v(Plant Roots & Treatment 1" in c][0]
    nasa = de[col]
    pooled = d_lib.m1(cnt, T1, grp, return_table=True)["table"]["lfc"]
    q1 = d_lib.m1(cnt, Q1, grp, return_table=True)["table"]["lfc"]
    c1 = nasa.index.intersection(pooled.index); c2 = nasa.index.intersection(q1.index)
    print(f"  T{k}: pooled {np.corrcoef(nasa.loc[c1], pooled.loc[c1])[0, 1]:.3f}; Q1-only {np.corrcoef(nasa.loc[c2], q1.loc[c2])[0, 1]:.3f}")

# (c)
D = "data/OSD-321/"
cnt = d_lib.read_counts(D + "GLDS-321_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
st = pd.read_csv(D + "GLDS-321_rna_seq_SampleTable_GLbulkRNAseq.csv", index_col=0)["condition"]
unused = {"GSM4486051", "GSM4486055", "GSM4486069", "GSM4486072"}
print("\n(c) OSD-321: distance of each sample to the rest of its group of five (rank 1 = most distant)")
for g in sorted(st.unique()):
    mem = list(st[st == g].index)
    if len(mem) != 5:
        continue
    lc = d_lib.top_var_logcpm(cnt, mem, 2000)
    dm = 1 - np.corrcoef(lc.to_numpy().T)
    md = {m: dm[i, [j for j in range(5) if j != i]].mean() for i, m in enumerate(mem)}
    order = sorted(mem, key=lambda m: -md[m])
    u = [m for m in mem if m in unused][0]
    print(f"  {g}: unused {u} rank {order.index(u) + 1} of 5; distances " + ", ".join(f"{m[-3:]}:{md[m]:.4f}" for m in order))
