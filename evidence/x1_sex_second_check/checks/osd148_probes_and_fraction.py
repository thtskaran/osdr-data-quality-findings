"""OSD-148: (1) per-probe Xist/Y values for GSM1036010 vs the other arrays; (2) whole-array sex score from the most sex-different
non-marker probes (leave-one-out), independent of Xist/Y probes."""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, gzip
G = "<project>/external/verification/x1_sex_second_check/geo/"
cal = pd.read_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd148_calls.tsv", sep="\t", index_col=0)
ann = pd.read_csv(G + "gpl6887_id_symbol.tsv", sep="\t", header=None, names=["id", "sym"]).set_index("id").sym
d = pd.read_csv(G + "GSE42233_non-normalized.txt.gz", sep="\t", index_col=0)
sig = d[[c for c in d.columns if c.endswith("AVG_Signal")]]; sig.columns = [c.split(".")[0] for c in sig.columns]
l = np.log2(sig.clip(lower=1)); l = l - l.median()   # per-array median centring
# quantile normalise
r = l.rank(method="first").astype(int) - 1; srt = np.sort(l.values, axis=0).mean(axis=1)
q = pd.DataFrame(srt[r.values], index=l.index, columns=l.columns)
foc = "5355441026_B"; F = cal.index[cal.geo_sex == "F"].difference([foc]); M = cal.index[cal.geo_sex == "M"]
sym = ann.reindex(q.index)
marks = sym.isin(["Xist", "Eif2s3y", "Kdm5d", "Ddx3y", "Uty", "Zfy1", "Zfy2", "Tsix", "Sry"])
rows = []
for p in q.index[marks.values]:
    rows.append(dict(probe=p, gene=sym[p], F_mean=q.loc[p, F].mean(), F_sd=q.loc[p, F].std(), M_mean=q.loc[p, M].mean(), M_sd=q.loc[p, M].std(), focal=q.loc[p, foc]))
pd.set_option("display.width", 200); print(pd.DataFrame(rows).sort_values("gene").round(2).to_string(index=False))
# whole-array score on non-marker probes
X = q.loc[~marks.values]
def score(s):
    fe = [x for x in F if x != s]; me = [x for x in M if x != s]
    t = (X[me].mean(axis=1) - X[fe].mean(axis=1)) / np.sqrt(X[me].var(axis=1) / len(me) + X[fe].var(axis=1) / len(fe) + 1e-9)
    top = t.abs().sort_values(ascending=False).index[:300]
    d_ = X.loc[top, me].mean(axis=1) - X.loc[top, fe].mean(axis=1)
    return float((d_ * (X.loc[top, s] - X.loc[top, fe].mean(axis=1))).sum() / (d_ ** 2).sum())
sc = pd.Series({s: score(s) for s in q.columns}); lab = cal.geo_sex.reindex(sc.index)
print("\nmale-fraction score (0=F mean, 1=M mean), leave-one-out:")
print(pd.DataFrame({"s": sc, "lab": lab}).groupby("lab").s.describe().round(2))
print("focal GSM1036010:", round(sc[foc], 2))
sc.round(3).to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/osd148_fraction.tsv", sep="\t")
