"""J2-3: within each true organ of OSD-217, do the six libraries split into the two GEO title trios more clearly
than into any other 3-v-3 split? (settings fixed before the run: ../stated-before-running.md)."""
import itertools
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from scipy.cluster.hierarchy import linkage, fcluster

D = "data/OSD-217/"
raw = pd.read_csv(D + "GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
cpm = raw / raw.sum() * 1e6


def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p)
    q = np.empty(n); q[o] = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1)


for organ, cols in [("leaf", [c for c in raw.columns if "_FLT_" in c]),
                    ("root", [c for c in raw.columns if "_GC_" in c])]:
    C = cpm[cols]
    keep = (C > 1).sum(axis=1) >= 3
    L = np.log2(C[keep] + 1)
    print(f"\n== true {organ}: {len(cols)} libraries, {keep.sum()} genes with CPM > 1 in >= 3")
    title_trio = set(cols[:3])  # first three in NASA order share a GEO title trio
    print("   GEO title trios:", [c.replace('Atha_Ws_', '') for c in cols[:3]], "v", [c.replace('Atha_Ws_', '') for c in cols[3:]])
    res = []
    for g1 in itertools.combinations(cols, 3):
        if cols[0] not in g1:
            continue  # each split once
        g2 = [c for c in cols if c not in g1]
        t, p = ttest_ind(L[list(g1)], L[g2], axis=1)
        p = np.nan_to_num(p, nan=1.0)
        lfc = L[list(g1)].mean(axis=1) - L[g2].mean(axis=1)
        q = bh(p)
        res.append(dict(split=" + ".join(c.replace("Atha_Ws_", "") for c in g1),
                        title_trio=set(g1) == title_trio,
                        n_p001=int((p < 0.001).sum()),
                        n_q05_lfc1=int(((q < 0.05) & (lfc.abs() > 1)).sum())))
    r = pd.DataFrame(res).sort_values("n_p001", ascending=False)
    print(r.to_string(index=False))
    Z = linkage(L.T.values, method="average", metric="correlation")
    cl = fcluster(Z, 2, criterion="maxclust")
    print("   average-linkage 2 clusters:", dict(zip([c.replace('Atha_Ws_', '') for c in cols], cl)))
    Cm = L.corr()
    within = [Cm.loc[a, b] for a, b in itertools.combinations(cols, 2) if (a in title_trio) == (b in title_trio)]
    across = [Cm.loc[a, b] for a, b in itertools.combinations(cols, 2) if (a in title_trio) != (b in title_trio)]
    print(f"   log2 CPM Pearson within title trios {min(within):.4f}-{max(within):.4f} (mean {np.mean(within):.4f}); across {min(across):.4f}-{max(across):.4f} (mean {np.mean(across):.4f})")
