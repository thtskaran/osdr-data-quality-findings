"""OSD-152 (GSE8917; Agilent Whole Human Genome 4x44K, one-colour Cy3): sex call for each of the 50 arrays from the ORIGINAL Feature Extraction files
(GSM225984..GSM226033 .txt.gz): XIST and Y-gene probe signals (gProcessedSignal, gMeanSignal, background), plus an independent whole-array score from
the most sex-different non-marker probes (leave-one-out).  Output: osd152_raw_calls.tsv"""
import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np, gzip, glob, io, re
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"; CK = ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/"
def read_fe(path):
    txt = gzip.open(path, "rt").read().split("\n")
    i = next(k for k, l in enumerate(txt) if l.startswith("FEATURES"))
    df = pd.read_csv(io.StringIO("\n".join(txt[i:])), sep="\t", usecols=lambda c: c in ("FeatureNum", "ControlType", "ProbeName", "GeneName", "gProcessedSignal", "gMeanSignal", "gBGMedianSignal", "gIsWellAboveBG", "gIsFound", "gIsSaturated", "gIsFeatNonUnifOL", "gIsBGNonUnifOL"))
    df = df[df.ControlType == 0]
    return df
G = pd.read_csv(ROOT + "data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv", usecols=["SYMBOL", "ProbeName"])
Y = {"RPS4Y1", "DDX3Y", "KDM5D", "UTY", "EIF1AY", "ZFY", "USP9Y", "TXLNGY", "NLGN4Y", "PRKY"}
xprobes = set(G[G.SYMBOL == "XIST"].ProbeName); yprobes = set(G[G.SYMBOL.isin(Y)].ProbeName)
sig = {}; rows = []
meta = pd.read_csv(CK + "osd152_geo_matrix.tsv", sep="\t", index_col=0)   # GEO labels (title/gender/age) + NASA label
for f in sorted(glob.glob(X + "raw152/GSM*.txt.gz")):
    g = f.split("/")[-1][:9]
    try: d = read_fe(f)
    except Exception as e: print("skip", g, e); continue
    d = d.groupby("ProbeName").agg(ps=("gProcessedSignal", "mean"), mean=("gMeanSignal", "mean"), bg=("gBGMedianSignal", "mean"), well=("gIsWellAboveBG", "max"))
    sig[g] = np.log2(d.ps.clip(lower=1))
    xr = d.loc[d.index.isin(xprobes)]; yr = d.loc[d.index.isin(yprobes)]
    rows.append(dict(gsm=g, XIST_log2=np.log2(xr.ps.clip(lower=1)).mean(), XIST_well=int(xr.well.sum()), XIST_n=len(xr),
                     Y_log2=np.log2(yr.ps.clip(lower=1)).mean(), Y_well=int(yr.well.sum()), Y_n=len(yr),
                     XIST_sig_over_bg=float((xr["mean"] / xr.bg).mean())))
R = pd.DataFrame(rows).set_index("gsm")
R["gap"] = R.Y_log2 - R.XIST_log2
S = pd.DataFrame(sig)
# independent whole-array score
ref_f = R.index[(R.XIST_log2 > 9) & (R.Y_log2 < 6)]; ref_m = R.index[(R.XIST_log2 < 5) & (R.Y_log2 > 6)]
mk = S.index.isin(xprobes | yprobes)
Z = S.loc[~mk]; Z = Z.loc[Z.notna().all(axis=1)]
def score(s):
    fe = [x for x in ref_f if x != s]; me = [x for x in ref_m if x != s]
    t = (Z[me].mean(axis=1) - Z[fe].mean(axis=1)) / np.sqrt(Z[me].var(axis=1) / len(me) + Z[fe].var(axis=1) / len(fe) + 1e-9)
    top = t.abs().sort_values(ascending=False).index[:200]
    d_ = Z.loc[top, me].mean(axis=1) - Z.loc[top, fe].mean(axis=1)
    return float((d_ * (Z.loc[top, s] - Z.loc[top, fe].mean(axis=1))).sum() / (d_ ** 2).sum())
R["array_score_0F_1M"] = [score(s) for s in R.index]
R = R.join(meta[["title", "Gender", "Age", "nasa_sex"]])
R["raw_call"] = np.where((R.XIST_log2 > 8), "F-like", np.where(R.XIST_log2 < 8, "M-like", "?"))
R["label"] = R.nasa_sex.str[0]
R["contradiction"] = ((R.raw_call == "F-like") & (R.label == "M")) | ((R.raw_call == "M-like") & (R.label == "F"))
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 100)
cols = ["title", "nasa_sex", "XIST_log2", "XIST_well", "Y_log2", "Y_well", "gap", "array_score_0F_1M", "raw_call", "contradiction"]
print(R.sort_values("gap")[cols].round(2).assign(title=lambda d: d.title.str[12:]).to_string())
print("\ncontradictions:", int(R.contradiction.sum()), "of", len(R))
R.round(3).to_csv(CK + "osd152_raw_calls.tsv", sep="\t")
