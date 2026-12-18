"""X-dosage score from X-escape gametologs (mouse Ddx3x, Kdm5c, Eif2s3x, Kdm6a): per sample s = mean over genes of
(log2cpm - muF)/(muM - muF), muF/muM = means of the OTHER recorded-F / recorded-M samples of the same study (leave-one-out).
XX female -> ~0 ; one X (male or X0) -> ~1. Usage: escape_score.py counts.csv labels.csv focal1,focal2 [mouse|human]"""
import warnings; warnings.filterwarnings("ignore")
import sys, json, pandas as pd, numpy as np
f, lab, focal = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
sp = sys.argv[4] if len(sys.argv) > 4 else "mouse"
M = json.load(open(f"<project>/external/verification/x1_sex_second_check/markers/markers_{sp}.json"))
esc = {d["gene_id"]: g for g, d in M.items() if g in (["Ddx3x", "Kdm5c", "Eif2s3x", "Kdm6a"] if sp == "mouse" else ["DDX3X", "KDM5C", "EIF2S3", "KDM6A"])}
c = pd.read_csv(f, index_col=0); c.index = c.index.astype(str).str.replace(r"\..*$", "", regex=True)
l = np.log2((c / c.sum() * 1e6).loc[lambda x: x.index.isin(esc)] + 1); l.index = [esc[i] for i in l.index]; l.columns = l.columns.astype(str)
L = pd.read_csv(lab).set_index("sample").rec; L.index = L.index.astype(str)
Fs = [s for s in l.columns if L.get(s) == "F"]; Ms = [s for s in l.columns if L.get(s) == "M"]
out = {}
for s in l.columns:
    fe = [x for x in Fs if x != s and x not in focal]; me = [x for x in Ms if x != s and x not in focal]
    muF = l[fe].mean(axis=1)
    if me:
        d = l[me].mean(axis=1) - muF
        out[s] = float(((l[s] - muF) / d).mean())
    else:
        out[s] = float(((l[s] - muF) / l[fe].std(axis=1)).mean())   # z vs females only
o = pd.Series(out); lab_ = pd.Series({s: L.get(s) for s in o.index})
df = pd.DataFrame({"score": o, "rec": lab_})
print(("scale: 0 = female mean, 1 = male mean (z vs F if no males)" if Ms else "z vs females (no males in study)"))
print(df.groupby("rec").score.describe().round(2))
print(df.loc[focal].round(2))
rf = df[(df.rec == "F") & (~df.index.isin(focal))].score
for s in focal: print(s, "percentile among other recorded females:", round(float((rf < df.score[s]).mean() * 100 if Ms else (rf > df.score[s]).mean() * 100), 1), "% below/above; n=", len(rf))
