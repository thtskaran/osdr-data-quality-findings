"""B109 mapping: which of the depositor's 12 libraries (GEO GSE95586 workbook, per-sample CPM columns X01..X12,
labelled by the depositor) does each column of OSD-217's normalized table resemble most?
Test (stated before running): Spearman correlation of log2(value+1) across the genes present in both tables
(the 609 genes of the LEAF workbook plus the 65 of the ROOT workbook); best match = highest rho.
The table columns are NASA's (older-generation; the only expression table OSD-217 has)."""
import numpy as np
import pandas as pd

ROOT = "."
Q = f"{ROOT}/blind-check/answers/plant/checks"
dep = []
for f in ["GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp__sheet1.tsv",
          "GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp__sheet1.tsv"]:
    d = pd.read_csv(f"{Q}/xlsx_osd217/{f}", sep="\t", dtype=str)
    cols = [c for c in d.columns if c.startswith("X") and "_" in c]
    d = d[["GeneID"] + cols].copy()
    dep.append(d)
dep = pd.concat(dep).drop_duplicates("GeneID").set_index("GeneID").astype(float)
nasa = pd.read_csv(f"{ROOT}/data/OSD-217/GLDS-217_rna_seq_Normalized_Counts.csv", index_col=0)
nasa.index = nasa.index.astype(str).str.upper()
genes = dep.index.intersection(nasa.index)
print("genes used", len(genes))
a = np.log2(nasa.loc[genes] + 1)
b = np.log2(dep.loc[genes] + 1)
rho = pd.DataFrame(index=a.columns, columns=b.columns, dtype=float)
for x in a.columns:
    for y in b.columns:
        rho.loc[x, y] = a[x].rank().corr(b[y].rank())
rho.round(3).to_csv(f"{Q}/b109_map_rho.csv")
for x in a.columns:
    s = rho.loc[x].sort_values(ascending=False)
    print(f"{x:28s} best {s.index[0]:14s} rho {s.iloc[0]:.3f} | 2nd {s.index[1]:14s} {s.iloc[1]:.3f}")
