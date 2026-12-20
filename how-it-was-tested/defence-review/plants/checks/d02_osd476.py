"""D3 check 02: OSD-476. Pre-registered before running (../stated-before-running.md).
Split test inside NASA's JSC-1A group (8; suspect GSM5691027-030); effect on each Apollo site v JSC with power
controls (every 4 of the 8); Apollo 11 leave-one-out; M2 two-group and one 20-sample M2 model (to explain why two
earlier runs' 'site v JSC 1-4' counts differ ten-fold).
"""
import sys, itertools, warnings
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

D = "data/OSD-476/"
cnt = d_lib.read_counts(D + "GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
st = pd.read_csv(D + "GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv", index_col=0)["condition"]
JSC = list(st[st == "JSC.1A.lunar.simulant"].index)
S = ["GSM5691027", "GSM5691028", "GSM5691029", "GSM5691030"]
R = [x for x in JSC if x not in S]
SITES = {k: list(st[st == f"Apollo.{k}.regolith"].index) for k in ("11", "12", "17")}
print("JSC", JSC, "suspect", S, "rest", R); print("sites", SITES)
print("library sizes (M):", {c: round(cnt[c].sum() / 1e6, 1) for c in cnt.columns})

de = pd.read_csv(D + "GLDS-476_rna_seq_differential_expression_GLbulkRNAseq.csv",
                 usecols=lambda c: c.startswith("Adj.p.value_") and "JSC" in c)
print("\nNASA published genes Adj.p<0.05:")
for c in de.columns:
    print(f"  {c[12:]}: {(de[c] < 0.05).sum()}")

# 1. split test: 35 unordered 4+4 splits
print("\n1. Split test inside JSC-1A group (8 samples, 35 splits)")
lc = d_lib.top_var_logcpm(cnt, JSC, 2000)
seen, res = set(), []
for s in itertools.combinations(JSC, 4):
    rest = tuple(x for x in JSC if x not in s)
    key = frozenset([frozenset(s), frozenset(rest)])
    if key in seen:
        continue
    seen.add(key)
    r = d_lib.m1(cnt, list(s), list(rest))
    res.append((set(s) in (set(S), set(R)), "+".join(x[-2:] for x in s), r["fdr05"], r["fdr05_lfc1"],
                d_lib.t2_stat(lc, list(s), list(rest))))
res.sort(key=lambda x: -x[2])
for dec, lab, n, n1, t2 in res[:8]:
    print(f"  {'*' if dec else ' '} {lab:14s} v rest  M1 {n:6d} ({n1:5d})  T2 {t2:.4f}")
d = [x for x in res if x[0]][0]
o = [x for x in res if not x[0]]
print(f"  declared rank T1 {1 + sum(x[2] > d[2] for x in o)}/35, T2 {1 + sum(x[4] > d[4] for x in o)}/35; "
      f"T1 next highest {max(x[2] for x in o)}; T2 next highest {max(x[4] for x in o):.4f}; "
      f"other splits' T1 median {np.median([x[2] for x in o]):.0f}")

# 2. effect: each site v every 4 of the 8 JSC
print("\n2. Site (4) v JSC, M1: all 8 (NASA), plates 1-4 (paper), plates 5-8, and the 70 choices of 4")
for k, site in SITES.items():
    full = d_lib.m1(cnt, JSC, site, return_table=True)
    rows = []
    for s in itertools.combinations(JSC, 4):
        r = d_lib.m1(cnt, list(s), site, return_table=True)
        common = full["table"].index.intersection(r["table"].index)
        rr = np.corrcoef(full["table"].loc[common, "lfc"], r["table"].loc[common, "lfc"])[0, 1]
        nS = sum(x in S for x in s)
        rows.append((nS, r["fdr05"], r["fdr05_lfc1"], rr))
    p14 = [x for x in rows if x[0] == 0][0]
    p58 = [x for x in rows if x[0] == 4][0]
    mixed = [x for x in rows if 0 < x[0] < 4]
    print(f"  Apollo {k}: all 8 {full['fdr05']} ({full['fdr05_lfc1']}); plates 1-4 {p14[1]} ({p14[2]}) r {p14[3]:.3f}; "
          f"plates 5-8 {p58[1]} ({p58[2]}) r {p58[3]:.3f}")
    for nS in (1, 2, 3):
        g = [x for x in rows if x[0] == nS]
        print(f"     sets with {nS} of plates 5-8 (n={len(g)}): genes {min(x[1] for x in g)}-{max(x[1] for x in g)} "
              f"(median {np.median([x[1] for x in g]):.0f}); r {min(x[3] for x in g):.3f}-{max(x[3] for x in g):.3f}")

# 3. Apollo 11 leave-one-out against plates 1-4
print("\n3. Apollo 11 leave-one-out v JSC plates 1-4, M1")
A11 = SITES["11"]
r = d_lib.m1(cnt, R, A11)
print(f"  all four: {r['fdr05']} ({r['fdr05_lfc1']})")
for x in A11:
    r = d_lib.m1(cnt, R, [y for y in A11 if y != x])
    print(f"  without {x}: {r['fdr05']} ({r['fdr05_lfc1']})")

# 4. M2 two-group
print("\n4. M2 two-group")
print(f"  plates 5-8 v 1-4: {d_lib.m2(cnt, R, S)}", flush=True)
for k, site in SITES.items():
    a = d_lib.m2(cnt, JSC, site); b = d_lib.m2(cnt, R, site)
    print(f"  Apollo {k}: v all 8 {a['fdr05']} ({a['fdr05_lfc1']}); v plates 1-4 {b['fdr05']} ({b['fdr05_lfc1']})", flush=True)

# 5. M2 one model on all 20 samples, five groups (A11, A12, A17, JSC1-4, JSC5-8)
print("\n5. M2, one 20-sample model with plates 1-4 and 5-8 as separate groups")
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
from pydeseq2.default_inference import DefaultInference
grp = {}
for k, site in SITES.items():
    for x in site:
        grp[x] = f"A{k}"
for x in R:
    grp[x] = "JSCa"
for x in S:
    grp[x] = "JSCb"
cols = list(grp)
c = cnt[cols].T
c = c.loc[:, c.sum(axis=0) > 0]
meta = pd.DataFrame({"g": [grp[x] for x in cols]}, index=cols)
inf = DefaultInference(n_cpus=2)
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    dds = DeseqDataSet(counts=c, metadata=meta, design="~g", refit_cooks=True, inference=inf, quiet=True)
    dds.deseq2()
    for k in ("11", "12", "17"):
        for ref in ("JSCa", "JSCb"):
            ds = DeseqStats(dds, contrast=["g", f"A{k}", ref], inference=inf, quiet=True)
            ds.summary()
            p = ds.results_df["padj"].fillna(1)
            print(f"  A{k} v {ref}: {(p < 0.05).sum()}", flush=True)
