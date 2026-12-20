"""J2-1: same-organ v different-organ library correlations in OSD-217 on three scales (settings fixed before the run: ../stated-before-running.md)."""
import itertools
import numpy as np
import pandas as pd

D = "data/OSD-217/"


def true_organ(c):
    if "_FLT_" in c:
        return "leaf"   # root_FLT and leaf_FLT are leaves by the data
    return "root"       # root_GC and leaf_GC are roots by the data


def run(path, label, logfilter=False):
    t = pd.read_csv(D + path, index_col=0)
    if logfilter:
        m = t[np.log2(t + 1).mean(axis=1) > np.log2(21)]
    else:
        m = t[t.mean(axis=1) > 20]
    print(f"\n== {label}: {path}; genes kept {len(m)} of {len(t)}; filter {'log2 mean > log2(21)' if logfilter else 'linear mean > 20'}")
    org = {c: true_organ(c) for c in m.columns}
    mats = {
        "Pearson log2(x+1)": np.log2(m + 1).corr(),
        "Pearson linear": m.corr(),
        "Spearman": m.corr(method="spearman"),
    }
    for name, C in mats.items():
        same = [C.loc[a, b] for a, b in itertools.combinations(m.columns, 2) if org[a] == org[b]]
        diff = [C.loc[a, b] for a, b in itertools.combinations(m.columns, 2) if org[a] != org[b]]
        print(f"  {name:20s} same-organ n={len(same)} min {min(same):.3f} (max {max(same):.3f}) | different-organ n={len(diff)} max {max(diff):.3f} (min {min(diff):.3f})")
    return t


t = run("GLDS-217_rna_seq_Normalized_Counts.csv", "MAIN")
print("\nOrgan used, with RBCS1A (AT1G67090) and PRP3 (AT3G62680) normalised counts:")
for c in t.columns:
    print(f"  {c:24s} {true_organ(c):5s} RBCS1A {t.loc['AT1G67090', c]:>10.0f} PRP3 {t.loc['AT3G62680', c]:>8.0f}")
run("GLDS-217_rna_seq_Normalized_Counts.csv", "SENSITIVITY", logfilter=True)
run("GLDS-217_rna_seq_Unnormalized_Counts.csv", "SENSITIVITY")
