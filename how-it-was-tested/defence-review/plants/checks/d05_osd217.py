"""D3 check 05: OSD-217. Pre-registered before running (../stated-before-running.md; flight-status test added 20 Dec).
Only generation NASA publishes for OSD-217: GLDS-217_rna_seq_Unnormalized_Counts.csv (no GLbulkRNAseq files; live list
checked 19 Dec). (1) Organ by markers, validated on the six undisputed libraries first. (2) Within each true organ,
rank of the GEO title-trio split among the 10 splits (T1, T2).
"""
import sys, itertools
sys.path.insert(0, "how-it-was-tested/defence-review/plants/checks")
import numpy as np, pandas as pd
import d_lib

D = "data/OSD-217/"
cnt = d_lib.read_counts(D + "GLDS-217_rna_seq_Unnormalized_Counts.csv")
LEAF = ["AT1G67090", "AT2G05070", "AT3G01500", "AT5G54270"]
ROOT = ["AT3G62680", "AT5G49270", "AT5G43350", "AT1G12040"]
lg = np.log2(cnt + 1)
score = lg.loc[LEAF].mean() - lg.loc[ROOT].mean()
undisputed = [c for c in cnt.columns if "root_GC" in c or "leaf_FLT" in c]
disputed = [c for c in cnt.columns if c not in undisputed]
def call(s):
    return "leaf" if s > 2 else ("root" if s < -2 else "undetermined")
print("(1) organ score = mean log2 leaf markers - mean log2 root markers (leaf if > 2, root if < -2)")
print("  validation on undisputed libraries:")
ok = 0
for c in undisputed:
    lab = "leaf" if "leaf" in c else "root"
    ok += call(score[c]) == lab
    print(f"    {c:24s} label {lab:4s} score {score[c]:7.2f} call {call(score[c])}")
print(f"  validation: {ok} of {len(undisputed)} correct")
print("  disputed libraries:")
for c in disputed:
    lab = "leaf" if "leaf" in c else "root"
    print(f"    {c:24s} label {lab:4s} score {score[c]:7.2f} call {call(score[c])}")

print("\n(2) within each true organ: the 10 splits of its six libraries; declared = by GEO title trio")
true_leaf = [c for c in cnt.columns if call(score[c]) == "leaf"]
true_root = [c for c in cnt.columns if call(score[c]) == "root"]
for organ, six in (("leaf", true_leaf), ("root", true_root)):
    trio_a = [c for c in six if c in disputed]
    print(f"  {organ}: {six}")
    lc = d_lib.top_var_logcpm(cnt, six, 2000)
    seen, res = set(), []
    for s in itertools.combinations(six, 3):
        rest = [x for x in six if x not in s]
        key = frozenset([frozenset(s), frozenset(rest)])
        if key in seen:
            continue
        seen.add(key)
        r = d_lib.m1(cnt, list(s), rest)
        dec = set(s) == set(trio_a) or set(rest) == set(trio_a)
        res.append((dec, "+".join(x.replace("Atha_Ws_", "") for x in s), r["fdr05"], r["fdr05_lfc1"],
                    d_lib.t2_stat(lc, list(s), rest)))
    res.sort(key=lambda x: -x[2])
    for dec, lab, n, n1, t2 in res:
        print(f"    {'*' if dec else ' '} {lab:52s} v rest  M1 {n:6d} ({n1:5d})  T2 {t2:.4f}")
    d = [x for x in res if x[0]][0]
    o = [x for x in res if not x[0]]
    print(f"    declared rank T1 {1 + sum(x[2] > d[2] for x in o)}/10, T2 {1 + sum(x[4] > d[4] for x in o)}/10; "
          f"next T1 {max(x[2] for x in o)}")
    m = d_lib.m2(cnt, [x for x in six if x not in trio_a], trio_a)
    print(f"    M2 title-trio split: {m}", flush=True)
