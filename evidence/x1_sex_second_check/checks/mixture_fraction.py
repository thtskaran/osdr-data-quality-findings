"""Estimate, for each sample, the 'male fraction' from the whole sex-dimorphic transcriptome, independent of Xist/Y genes.
Reference = samples that are unambiguous on BOTH markers (mouse/human thresholds set per run: --ty --tx).
Genes = the N most sex-different genes (by |t| between reference M and F, marker genes themselves EXCLUDED, min mean 20 CPM).
For each sample (leave-one-out if it is a reference sample) f = sum_g d_g (x_g - muF_g) / sum_g d_g^2, with d = muM - muF, x in CPM.
Usage: mixture_fraction.py <species> <counts.csv> <out.tsv> <ty> <txf> [N=300]
  ty = min Y CPM to be a reference male (and Xist must be < txm); txf = min Xist CPM to be a reference female (and Y < 1)"""
import warnings; warnings.filterwarnings("ignore")
import sys, json, pandas as pd, numpy as np
sp, f, out, ty, txf = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
N = int(sys.argv[6]) if len(sys.argv) > 6 else 300
M = json.load(open(f"<project>/external/verification/x1_sex_second_check/markers/markers_{sp}.json"))
mk = {d["gene_id"] for d in M.values() if d["role"] in ("X", "Y", "Xhom")}
mkx = {d["gene_id"] for d in M.values() if d["role"] == "X"}; mky = {d["gene_id"] for d in M.values() if d["role"] == "Y"}
c = pd.read_csv(f, index_col=0); c.index = c.index.astype(str).str.replace(r"\..*$", "", regex=True)
cpm = c / c.sum() * 1e6
xs = cpm.loc[cpm.index.isin(mkx)].sum(); ys = cpm.loc[cpm.index.isin(mky)].sum()
refM = [s for s in cpm.columns if ys[s] >= ty and xs[s] < 5]
refF = [s for s in cpm.columns if xs[s] >= txf and ys[s] < 1]
print("reference M:", refM, "\nreference F:", refF)
G = cpm.loc[~cpm.index.isin(mk)]
G = G[G.mean(axis=1) >= 20]
rows = []
def fit(excl):
    m = [s for s in refM if s != excl]; fe = [s for s in refF if s != excl]
    lm, lf = np.log2(G[m] + 1), np.log2(G[fe] + 1)
    t = (lm.mean(1) - lf.mean(1)) / np.sqrt(lm.var(1) / len(m) + lf.var(1) / len(fe) + 1e-6)
    top = t.abs().sort_values(ascending=False).index[:N]
    muM = G.loc[top, m].mean(1); muF = G.loc[top, fe].mean(1)
    return top, muM, muF
for s in cpm.columns:
    top, muM, muF = fit(s if (s in refM or s in refF) else None)
    d = muM - muF; x = G.loc[top, s]
    fm = float((d * (x - muF)).sum() / (d * d).sum())
    rows.append(dict(sample=s, Xist_cpm=xs[s], Y_cpm=ys[s], male_fraction_transcriptome=fm,
                     male_fraction_Y=ys[s] / np.mean([ys[r] for r in refM]), female_fraction_Xist=xs[s] / np.mean([xs[r] for r in refF])))
o = pd.DataFrame(rows).set_index("sample"); o.round(3).to_csv(out, sep="\t"); print(o.round(2).to_string())
