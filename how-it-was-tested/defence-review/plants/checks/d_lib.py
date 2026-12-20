"""D3 shared methods (written 2026-12-19/20, before any expression result of D3 was seen).

M1: TMM + log2 CPM (prior count 2) + two-group linear model + empirical Bayes moderated t (limma's fitFDist,
    constant prior) + Benjamini-Hochberg. Filter: CPM >= 1 in at least min(|A|,|B|) samples of the comparison.
M2: pydeseq2 0.7 two-group Wald test, BH, padj < 0.05 (model fitted on the samples of the comparison only).
Split statistics for distinguishability tests: T1 = M1 gene count; T2 = mean between minus mean within
(1 - Pearson r) distance on log2 CPM of the 2,000 most variable genes of the group.
"""
import numpy as np
import pandas as pd
from scipy import special, stats


# ----------------------------------------------------------------------------------------------- input
def read_counts(path, samples=None):
    df = pd.read_csv(path, index_col=0)
    if samples is not None:
        df = df[list(samples)]
    return df.round().astype(np.int64)


# ----------------------------------------------------------------------------------------------- TMM
def tmm_factors(counts, logratio_trim=0.3, sum_trim=0.05):
    """edgeR calcNormFactors(method='TMM') with default settings. counts: genes x samples ndarray."""
    y = np.asarray(counts, dtype=float)
    lib = y.sum(axis=0)
    # reference column: upper quartile of counts/lib closest to the mean upper quartile
    uq = np.array([np.quantile(y[:, j] / lib[j], 0.75) for j in range(y.shape[1])])
    ref = int(np.argmin(np.abs(uq - uq.mean())))
    f = np.ones(y.shape[1])
    for k in range(y.shape[1]):
        if k == ref:
            continue
        obs, refc = y[:, k], y[:, ref]
        nO, nR = lib[k], lib[ref]
        ok = (obs > 0) & (refc > 0)
        o, r = obs[ok], refc[ok]
        logR = np.log2((o / nO) / (r / nR))
        absE = (np.log2(o / nO) + np.log2(r / nR)) / 2
        v = (nO - o) / nO / o + (nR - r) / nR / r
        n = len(logR)
        loL = np.floor(n * logratio_trim) + 1
        hiL = n + 1 - loL
        loS = np.floor(n * sum_trim) + 1
        hiS = n + 1 - loS
        rL = stats.rankdata(logR)
        rS = stats.rankdata(absE)
        keep = (rL >= loL) & (rL <= hiL) & (rS >= loS) & (rS <= hiS)
        f[k] = 2 ** (np.sum(logR[keep] / v[keep]) / np.sum(1 / v[keep]))
    f = f / np.exp(np.mean(np.log(f)))
    return f


def log_cpm(counts, prior=2.0):
    y = np.asarray(counts, dtype=float)
    eff = y.sum(axis=0) * tmm_factors(y)
    pc = prior * eff / eff.mean()
    return np.log2((y + pc) / (eff + 2 * pc) * 1e6)


# ----------------------------------------------------------------------------------------------- eBayes
def trigamma_inverse(x):
    x = np.asarray(x, dtype=float)
    y = 0.5 + 1 / x
    for _ in range(50):
        tri = special.polygamma(1, y)
        dif = tri * (1 - tri / x) / special.polygamma(2, y)
        y = y + dif
        if np.max(-dif / y) < 1e-8:
            break
    return y


def fit_fdist(s2, df):
    s2 = np.maximum(s2, 1e-12)
    z = np.log(s2)
    e = z - special.digamma(df / 2) + np.log(df / 2)
    emean = e.mean()
    evar = np.sum((e - emean) ** 2) / (len(e) - 1) - special.polygamma(1, df / 2)
    if evar > 0:
        df0 = 2 * trigamma_inverse(evar)
        s02 = np.exp(emean + special.digamma(df0 / 2) - np.log(df0 / 2))
    else:
        df0 = np.inf
        s02 = np.exp(emean)
    return float(df0), float(s02)


def bh(p):
    p = np.asarray(p)
    n = len(p)
    order = np.argsort(p)
    ranked = p[order] * n / np.arange(1, n + 1)
    q = np.minimum.accumulate(ranked[::-1])[::-1]
    out = np.empty(n)
    out[order] = np.minimum(q, 1)
    return out


def m1(counts_df, a, b, return_table=False):
    """M1 two-group test. counts_df genes x samples (DataFrame); a, b lists of column names.
    Returns dict with n genes tested, n at FDR<0.05, n also |log2FC|>=1 (log2FC = mean(b) - mean(a))."""
    cols = list(a) + list(b)
    y = counts_df[cols].to_numpy(dtype=float)
    lib = y.sum(axis=0)
    cpm = y / lib * 1e6
    m = min(len(a), len(b))
    keep = (cpm >= 1).sum(axis=1) >= m
    yk = y[keep]
    lc = log_cpm(yk)
    na, nb = len(a), len(b)
    A, B = lc[:, :na], lc[:, na:]
    lfc = B.mean(axis=1) - A.mean(axis=1)
    df = na + nb - 2
    s2 = (((A - A.mean(axis=1, keepdims=True)) ** 2).sum(axis=1) + ((B - B.mean(axis=1, keepdims=True)) ** 2).sum(axis=1)) / df
    df0, s02 = fit_fdist(s2, df)
    if np.isinf(df0):
        s2p = np.full_like(s2, s02)
        dft = 1e6
    else:
        s2p = (df0 * s02 + df * s2) / (df0 + df)
        dft = df0 + df
    t = lfc / np.sqrt(s2p * (1 / na + 1 / nb))
    p = 2 * stats.t.sf(np.abs(t), dft)
    q = bh(p)
    out = {"tested": int(keep.sum()), "fdr05": int((q < 0.05).sum()),
           "fdr05_lfc1": int(((q < 0.05) & (np.abs(lfc) >= 1)).sum()), "df0": df0}
    if return_table:
        out["table"] = pd.DataFrame({"lfc": lfc, "p": p, "q": q}, index=counts_df.index[keep])
    return out


# ----------------------------------------------------------------------------------------------- M2
def m2(counts_df, a, b, n_cpus=2, return_table=False):
    """pydeseq2 two-group Wald test on the samples of the comparison. log2FC = b over a."""
    import warnings
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    from pydeseq2.default_inference import DefaultInference
    cols = list(a) + list(b)
    c = counts_df[cols].T
    c = c.loc[:, c.sum(axis=0) > 0]
    meta = pd.DataFrame({"condition": ["A"] * len(a) + ["B"] * len(b)}, index=cols)
    inf = DefaultInference(n_cpus=n_cpus)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        dds = DeseqDataSet(counts=c, metadata=meta, design="~condition", refit_cooks=True,
                           inference=inf, quiet=True)
        dds.deseq2()
        ds = DeseqStats(dds, contrast=["condition", "B", "A"], inference=inf, quiet=True)
        ds.summary()
    r = ds.results_df
    padj = r["padj"].to_numpy()
    lfc = r["log2FoldChange"].to_numpy()
    sig = np.nan_to_num(padj, nan=1.0) < 0.05
    out = {"fdr05": int(sig.sum()), "fdr05_lfc1": int((sig & (np.abs(lfc) >= 1)).sum())}
    if return_table:
        out["table"] = r[["log2FoldChange", "padj"]]
    return out


# ----------------------------------------------------------------------------------------------- splits
def top_var_logcpm(counts_df, samples, n_top=2000):
    y = counts_df[list(samples)].to_numpy(dtype=float)
    lib = y.sum(axis=0)
    keep = ((y / lib * 1e6) >= 1).sum(axis=1) >= 2
    lc = log_cpm(y[keep])
    v = lc.var(axis=1)
    idx = np.argsort(v)[::-1][:n_top]
    return pd.DataFrame(lc[idx], columns=list(samples))


def t2_stat(lc_df, s1, s2):
    r = np.corrcoef(lc_df.to_numpy().T)
    d = 1 - r
    cols = list(lc_df.columns)
    i1 = [cols.index(s) for s in s1]
    i2 = [cols.index(s) for s in s2]
    between = d[np.ix_(i1, i2)].mean()
    within = []
    for grp in (i1, i2):
        if len(grp) > 1:
            sub = d[np.ix_(grp, grp)]
            within.extend(sub[np.triu_indices(len(grp), 1)])
    return float(between - np.mean(within))
