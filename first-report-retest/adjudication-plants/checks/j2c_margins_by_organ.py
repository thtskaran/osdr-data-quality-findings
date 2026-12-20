"""J2-2c (added after j2b): the margin by which each named authors' column prefers its named NASA group over the other
group of the same true organ, reported separately for the leaf side (X02/04/06: root_FLT v leaf_FLT) and the root side
(X07/09/11: leaf_GC v root_GC), and the margin of the one-to-one replicate match over the next replicate."""
import numpy as np
import pandas as pd
D = "data/OSD-217/"
au = pd.concat([pd.read_excel(D + "GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx"),
                pd.read_excel(D + "GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx")]).drop_duplicates("GeneID").set_index("GeneID")
xcols = [c for c in au.columns if c.startswith("X") and c[1:3].isdigit()]
A = au[xcols].astype(float)
raw = pd.read_csv(D + "GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
nrm = pd.read_csv(D + "GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
cpm = raw / raw.sum() * 1e6
G = {k: [c for c in raw.columns if k in c] for k in ["root_GC", "root_FLT", "leaf_GC", "leaf_FLT"]}
PAIR = {"X02_GC1.LEAF": "Atha_Ws_root_FLT_Rep1", "X04_GC2.LEAF": "Atha_Ws_root_FLT_Rep2", "X06_GC3.LEAF": "Atha_Ws_root_FLT_Rep3",
        "X07_FT1.ROOT": "Atha_Ws_leaf_GC_Rep1", "X09_FT2.ROOT": "Atha_Ws_leaf_GC_Rep2", "X11_FT3.ROOT": "Atha_Ws_leaf_GC_Rep3"}
SIDE = {"leaf side (X02/04/06)": (["X02_GC1.LEAF", "X04_GC2.LEAF", "X06_GC3.LEAF"], "root_FLT", "leaf_FLT"),
        "root side (X07/09/11)": (["X07_FT1.ROOT", "X09_FT2.ROOT", "X11_FT3.ROOT"], "leaf_GC", "root_GC")}


def mat(N, Au, scale, method):
    if scale == "linear":
        N2, A2 = N, Au
    else:
        N2, A2 = np.log2(N + 1), np.log2(Au + 1)
        if scale == "centred log2":
            N2 = N2.sub(N2.mean(axis=1), axis=0); A2 = A2.sub(A2.mean(axis=1), axis=0)
    return pd.DataFrame({a: {n: pd.concat([N2[n], A2[a]], axis=1).corr(method=method).iloc[0, 1] for n in N.columns} for a in Au.columns})


rows = []
for gname, genes in [("651", A.index.intersection(raw.index)), ("649", A.index.intersection(nrm.index))]:
    for nname, N in [("CPM", cpm), ("normalised", nrm.reindex(raw.index).fillna(0))]:
        for scale in ["log2", "linear", "centred log2"]:
            for method in ["pearson", "spearman"]:
                M = mat(N.loc[genes], A.loc[genes], scale, method)
                for side, (acols, named, rival) in SIDE.items():
                    gaps = [M.loc[G[named], a].max() - M.loc[G[rival], a].max() for a in acols]
                    rep = []
                    for a in acols:
                        s = M[a].drop(PAIR[a]).max()
                        rep.append(M.loc[PAIR[a], a] - s)
                    rows.append(dict(genes=gname, nasa=nname, scale=scale, method=method, side=side,
                                     group_gap_min=round(min(gaps), 3), group_gap_max=round(max(gaps), 3),
                                     replicate_margin_min=round(min(rep), 3)))
r = pd.DataFrame(rows)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
print(r.to_string(index=False))
print("\nOver all 12 settings per side: group gap range")
print(r.groupby("side").agg(gap_min=("group_gap_min", "min"), gap_max=("group_gap_max", "max"),
                            replicate_margin_min=("replicate_margin_min", "min")).to_string())
