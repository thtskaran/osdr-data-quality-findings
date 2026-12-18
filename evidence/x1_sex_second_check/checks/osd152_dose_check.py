"""OSD-152: do p53-target genes (radiation response) follow the LABELLED dose within each labelled donor block? If yes the array->dose/donor
assignment is probably right and only sex labels are wrong; if not, arrays themselves are mis-assigned."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np
R = "<project>/"
d = pd.read_csv(R + "data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv")
g = ["CDKN1A", "DDB2", "FDXR", "GADD45A", "BBC3", "MDM2", "XPC", "TNFRSF10B", "PCNA", "BAX", "SESN1", "TRIAP1"]
cols = [c for c in d.columns if c.startswith("GSM")]
x = d[d.SYMBOL.isin(g)].groupby("SYMBOL")[cols].mean()
z = x.sub(x.mean(axis=1), axis=0).div(x.std(axis=1), axis=0).mean()
meta = pd.read_csv(R + "research_notes/NASA record verification/x1_sex_second_check/checks/osd152_geo_matrix.tsv", sep="\t", index_col=0)
z.index = [i.split("_")[0] for i in z.index]
t = meta.join(z.rename("p53_score"))
t["dose"] = t.title.str.extract(r"_([\d.]+)Gy_")[0].astype(float); t["time"] = t.title.str.extract(r"_(\d+)hr_")[0]; t["rep"] = t.title.str.extract(r"rep(\d)")[0]
print("Spearman(p53 score, labelled dose) per labelled donor block (5 arrays each):")
rows = []
for (tm, rp), s in t.groupby(["time", "rep"]):
    rho = s.p53_score.corr(s.dose, method="spearman"); rows.append((tm + "hr", "rep" + rp, round(rho, 2), s.p53_score.round(2).tolist()))
for r in rows: print(r)
print("overall Spearman across 50 arrays within time:", {tm: round(s.p53_score.corr(s.dose, method="spearman"), 2) for tm, s in t.groupby("time")})
