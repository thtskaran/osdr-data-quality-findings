"""For focal samples: Xist, Y genes, X-escape gametologs (Kdm6a, Kdm5c, Eif2s3x, Ddx3x) in CPM, compared with the study's
recorded-F and recorded-M groups (excluding focal), plus a z-score against recorded-F group. Usage: escape_check.py species counts.csv study_sample_table(csv: sample,rec) focal1,focal2..."""
import warnings; warnings.filterwarnings("ignore")
import sys, json, pandas as pd, numpy as np
sp, f, lab, focal = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(",")
M = json.load(open(f"<project>/external/verification/x1_sex_second_check/markers/markers_{sp}.json"))
genes = {d["gene_id"]: g for g, d in M.items()}
c = pd.read_csv(f, index_col=0); c.index = c.index.astype(str).str.replace(r"\..*$", "", regex=True)
cpm = (c / c.sum() * 1e6).loc[lambda x: x.index.isin(genes)]; cpm.index = [genes[i] for i in cpm.index]
L = pd.read_csv(lab).set_index("sample").rec; L.index = L.index.astype(str); cpm.columns = cpm.columns.astype(str)
F = [s for s in cpm.columns if L.get(s) == "F" and s not in focal]; Mm = [s for s in cpm.columns if L.get(s) == "M" and s not in focal]
rows = []
for g in cpm.index:
    r = dict(gene=g, role=M[g]["role"], F_mean=cpm.loc[g, F].mean(), F_sd=cpm.loc[g, F].std(), M_mean=cpm.loc[g, Mm].mean(), M_sd=cpm.loc[g, Mm].std())
    for s in focal: r[s] = cpm.loc[g, s]
    rows.append(r)
pd.set_option("display.width", 250)
print(f"n F={len(F)} n M={len(Mm)}"); print(pd.DataFrame(rows).round(1).to_string(index=False))
