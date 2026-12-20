"""J2-2b (added after j2 showed a one-to-one failure under linear Pearson): for each setting, does each named authors'
column correlate best with a NASA column of the named group (group level), and by how much does it beat the other
group of the same true organ (the within-organ, flight-or-ground discrimination)? Also: which pair fails under linear."""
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
G = {"root_GC": [c for c in raw.columns if "root_GC" in c], "root_FLT": [c for c in raw.columns if "root_FLT" in c],
     "leaf_GC": [c for c in raw.columns if "leaf_GC" in c], "leaf_FLT": [c for c in raw.columns if "leaf_FLT" in c]}
# named group, rival group of the same true organ, groups of the other true organ
PLAN = {"X02_GC1.LEAF": ("root_FLT", "leaf_FLT"), "X04_GC2.LEAF": ("root_FLT", "leaf_FLT"), "X06_GC3.LEAF": ("root_FLT", "leaf_FLT"),
        "X07_FT1.ROOT": ("leaf_GC", "root_GC"), "X09_FT2.ROOT": ("leaf_GC", "root_GC"), "X11_FT3.ROOT": ("leaf_GC", "root_GC")}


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
                for a, (named, rival) in PLAN.items():
                    best = M[a].idxmax()
                    rows.append(dict(genes=gname, nasa=nname, scale=scale, method=method, authors=a[:3],
                                     best=best.replace("Atha_Ws_", ""), best_in_named_group=best in G[named],
                                     named_max=round(M.loc[G[named], a].max(), 3), rival_max=round(M.loc[G[rival], a].max(), 3),
                                     gap_named_minus_rival=round(M.loc[G[named], a].max() - M.loc[G[rival], a].max(), 3)))
r = pd.DataFrame(rows)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 400)
s = r.groupby(["genes", "nasa", "scale", "method"]).agg(all_best_in_named_group=("best_in_named_group", "all"),
                                                         named_min=("named_max", "min"), named_max=("named_max", "max"),
                                                         rival_max=("rival_max", "max"), smallest_gap=("gap_named_minus_rival", "min")).reset_index()
print("Group level, per setting (named group = root_FLT for X02/04/06, leaf_GC for X07/09/11; rival = the other group of the same true organ):")
print(s.to_string(index=False))
print("\nRows where the best NASA column is not in the named group:")
print(r[~r.best_in_named_group].to_string(index=False))

print("\nLinear Pearson, 651 genes, CPM: full matrix (which replicate pairing fails one to one)")
M = mat(cpm.loc[A.index.intersection(raw.index)], A.loc[A.index.intersection(raw.index)], "linear", "pearson")
M.index = [c.replace("Atha_Ws_", "") for c in M.index]; M.columns = [c[:3] for c in M.columns]
print(M.round(3).to_string())
print("\nGenes with the largest share of the linear-scale variance (authors' X02 column):")
v = A.loc[A.index.intersection(raw.index), "X02_GC1.LEAF"]
print((v.sort_values(ascending=False).head(5)).round(0).to_string(), " | share of sum of squares from top 5 genes:",
      round(float((v.sort_values(ascending=False).head(5) ** 2).sum() / (v ** 2).sum()), 3))
