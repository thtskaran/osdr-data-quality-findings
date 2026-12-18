"""OSD-949: how unusual is the Xist signal of male GSM7711944? Raw Xist counts per male (STAR and RSEM), library sizes, ratio to female mean."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np
R = "<project>/data/OSD-949/"
rs = pd.read_csv(R + "GLDS-774_rna_seq_bulkRNASeq_v2_runsheet.csv", dtype=str).set_index("Sample Name")["Factor Value[Sex]"]
out = {}
for k, f in (("STAR", "GLDS-774_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv"), ("RSEM", "GLDS-774_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")):
    c = pd.read_csv(R + f, index_col=0); x = c.loc["ENSMUSG00000086503"]; out[k] = x
    out["lib_" + k] = c.sum()
d = pd.DataFrame(out); d["sex"] = rs
d["Xist_CPM_STAR"] = d.STAR / d.lib_STAR * 1e6
m = d[d.sex == "Male"].copy(); f = d[d.sex == "Female"]
print(m.round(2)[["STAR", "RSEM", "lib_STAR", "Xist_CPM_STAR"]].to_string())
others = m.drop("GSM7711944")
print("\nother 14 males: Xist STAR counts min/median/max:", others.STAR.min(), others.STAR.median(), others.STAR.max(), "| CPM max", round(others.Xist_CPM_STAR.max(), 2))
print("GSM7711944: STAR count", int(m.loc["GSM7711944", "STAR"]), "CPM", round(m.loc["GSM7711944", "Xist_CPM_STAR"], 2))
print("female Xist CPM: min/median/max", f.Xist_CPM_STAR.min().round(0), f.Xist_CPM_STAR.median().round(0), f.Xist_CPM_STAR.max().round(0))
print("GSM7711944 Xist as fraction of female median:", round(m.loc["GSM7711944", "Xist_CPM_STAR"] / f.Xist_CPM_STAR.median(), 4), "; other males' max fraction", round(others.Xist_CPM_STAR.max() / f.Xist_CPM_STAR.median(), 4))
