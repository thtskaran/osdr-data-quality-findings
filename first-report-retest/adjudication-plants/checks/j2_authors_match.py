"""J2-2: correlation of the authors' per-sample columns (GSE95586 workbooks, as hosted by NASA) with NASA's OSD-217
columns, under every combination of gene set, NASA table, scale and correlation type (settings fixed before the run: ../stated-before-running.md)."""
import numpy as np
import pandas as pd

D = "data/OSD-217/"
WB = {"ROOT": "GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx",
      "LEAF": "GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx"}
parts = {}
for k, f in WB.items():
    x = pd.read_excel(D + f)
    parts[k] = x
au = pd.concat(parts.values()).drop_duplicates("GeneID").set_index("GeneID")
xcols = [c for c in au.columns if c.startswith("X") and c[1:3].isdigit()]
A_all = au[xcols].astype(float)
print("authors' columns:", xcols)
print("rows per workbook:", {k: len(v) for k, v in parts.items()}, "distinct GeneIDs:", len(A_all))

raw = pd.read_csv(D + "GLDS-217_rna_seq_Unnormalized_Counts.csv", index_col=0)
nrm = pd.read_csv(D + "GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
cpm = raw / raw.sum() * 1e6
g_raw = A_all.index.intersection(raw.index)
g_nrm = A_all.index.intersection(nrm.index)
print("genes shared with unnormalised table:", len(g_raw), "| with normalised table:", len(g_nrm))
only = sorted(set(g_raw) - set(g_nrm))
print("in unnormalised but not normalised:", only)
for g in only:
    print("   ", g, "unnormalised row:", raw.loc[g].tolist(), "| authors' CPM:", A_all.loc[g].round(1).tolist())
print("authors' GeneIDs in neither table:", sorted(set(A_all.index) - set(raw.index)))

NAMED = {"X02_GC1.LEAF": "Atha_Ws_root_FLT_Rep1", "X04_GC2.LEAF": "Atha_Ws_root_FLT_Rep2", "X06_GC3.LEAF": "Atha_Ws_root_FLT_Rep3",
         "X07_FT1.ROOT": "Atha_Ws_leaf_GC_Rep1", "X09_FT2.ROOT": "Atha_Ws_leaf_GC_Rep2", "X11_FT3.ROOT": "Atha_Ws_leaf_GC_Rep3"}
LEAFLIKE_NASA = [c for c in raw.columns if "_FLT_" in c]


def corrmat(N, A, scale, method):
    if scale == "log2":
        N2, A2 = np.log2(N + 1), np.log2(A + 1)
    elif scale == "linear":
        N2, A2 = N, A
    elif scale == "centred log2":
        N2, A2 = np.log2(N + 1), np.log2(A + 1)
        N2 = N2.sub(N2.mean(axis=1), axis=0)
        A2 = A2.sub(A2.mean(axis=1), axis=0)
    M = pd.DataFrame(index=N.columns, columns=A.columns, dtype=float)
    for n in N.columns:
        for a in A.columns:
            M.loc[n, a] = pd.concat([N2[n], A2[a]], axis=1).corr(method=method).iloc[0, 1]
    return M


rows = []
for gname, genes, nasa_name, N in [("651 (unnormalised index)", g_raw, "CPM from unnormalised", cpm),
                                    ("651 (unnormalised index)", g_raw, "normalised", nrm.reindex(g_raw).fillna(0)),
                                    ("649 (normalised index)", g_nrm, "CPM from unnormalised", cpm),
                                    ("649 (normalised index)", g_nrm, "normalised", nrm)]:
    for scale in ["log2", "linear", "centred log2"]:
        for method in ["pearson", "spearman"]:
            M = corrmat(N.loc[genes], A_all.loc[genes], scale, method)
            vals, best_row, best_col, margin, other = [], [], [], [], []
            for a, n in NAMED.items():
                vals.append(M.loc[n, a])
                best_row.append(M.loc[n].idxmax() == a)          # authors' column that NASA column likes best
                best_col.append(M[a].idxmax() == n)              # NASA column that authors' column likes best
                s = M[a].sort_values(ascending=False)
                margin.append(s.iloc[0] - s.iloc[1])
                organ_of_a = "leaf" if a.endswith("LEAF") else "root"
                wrong = [c for c in M.index if (c in LEAFLIKE_NASA) != (organ_of_a == "leaf")]
                other.append(M.loc[wrong, a].max())
            rows.append(dict(genes=gname, nasa=nasa_name, scale=scale, method=method,
                             X02_04_06=f"{min(vals[:3]):.3f}-{max(vals[:3]):.3f}",
                             X07_09_11=f"{min(vals[3:]):.3f}-{max(vals[3:]):.3f}",
                             all_best_both_ways=all(best_row) and all(best_col),
                             margin_min=round(min(margin), 3), other_organ_max=round(max(other), 3)))
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 20)
out = pd.DataFrame(rows)
print("\nNamed pairs under each setting (r ranges; best both ways; smallest margin to second best; best value against a NASA column of the other true organ):")
print(out.to_string(index=False))
out.to_csv("first-report-retest/adjudication-plants/checks/j2_authors_match.csv", index=False)

print("\nPer workbook, CPM from unnormalised, log2 Pearson (uncentred) and centred log2 Pearson:")
for k, x in parts.items():
    xx = x.drop_duplicates("GeneID").set_index("GeneID")
    gg = xx.index.intersection(raw.index)
    for scale in ["log2", "centred log2", "linear"]:
        M = corrmat(cpm.loc[gg], xx.loc[gg, xcols].astype(float), scale, "pearson")
        v = [M.loc[n, a] for a, n in NAMED.items()]
        print(f"  {k} ({len(gg)} genes) {scale:13s} X02/04/06 {min(v[:3]):.3f}-{max(v[:3]):.3f}  X07/09/11 {min(v[3:]):.3f}-{max(v[3:]):.3f}")

print("\nFull matrix of the original setting (651 genes, CPM, centred log2, Pearson), for the record:")
M = corrmat(cpm.loc[g_raw], A_all.loc[g_raw], "centred log2", "pearson")
M.index = [c.replace("Atha_Ws_", "") for c in M.index]; M.columns = [c[:3] for c in M.columns]
print(M.round(3).to_string())
