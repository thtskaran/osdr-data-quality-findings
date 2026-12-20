"""Shared helpers for the third-batch plant checks (written for this batch).

Two tests are used to count genes that differ between two groups of samples:
  welch_bh : Welch t-test on log2(NASA normalised count + 1), Benjamini-Hochberg FDR.
             Genes kept if the mean normalised count over the samples in the comparison is >= 10.
  deseq    : DESeq2 (pydeseq2) on NASA's RSEM unnormalised counts rounded to integers,
             default size factors, Cook's and independent filtering on, Wald test.
The DESeq2 run is a stand-in for NASA's own pipeline (which also uses DESeq2 but adds per-gene
length offsets that the published counts do not carry); it is validated in each script by
re-deriving NASA's published contrast from the same samples before it is used on new groupings.
"""
import os
import sys
import warnings
import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(line_buffering=True)
sys.dont_write_bytecode = True
NCPU = 4


def bh(p):
    p = np.asarray(p, dtype=float)
    out = np.full(p.shape, np.nan)
    ok = ~np.isnan(p)
    pv = p[ok]
    n = len(pv)
    if n == 0:
        return out
    order = np.argsort(pv)
    ranked = pv[order] * n / (np.arange(n) + 1)
    ranked = np.minimum.accumulate(ranked[::-1])[::-1]
    ranked = np.clip(ranked, 0, 1)
    res = np.empty(n)
    res[order] = ranked
    out[ok] = res
    return out


def read_table(path, usecols=None):
    df = pd.read_csv(path, index_col=0, usecols=usecols)
    df.index = df.index.astype(str)
    return df


def welch_bh(norm, a_cols, b_cols, min_mean=10.0):
    """norm: genes x samples NASA normalised counts. Returns DataFrame (lfc b-a? no: a minus b)."""
    sub = norm[list(a_cols) + list(b_cols)]
    keep = sub.mean(axis=1) >= min_mean
    sub = sub[keep]
    la = np.log2(sub[list(a_cols)].values + 1)
    lb = np.log2(sub[list(b_cols)].values + 1)
    t, p = stats.ttest_ind(la, lb, axis=1, equal_var=False)
    p = np.where(np.isnan(p), 1.0, p)
    res = pd.DataFrame({"lfc": la.mean(1) - lb.mean(1), "p": p}, index=sub.index)
    res["padj"] = bh(res["p"].values)
    return res


def deseq(counts, a_cols, b_cols, label_a="A", label_b="B"):
    """DESeq2 on integer counts; log2FC is a over b. Returns DataFrame with log2FoldChange, pvalue, padj."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    cols = list(a_cols) + list(b_cols)
    c = counts[cols].round().astype(int)
    c = c[c.sum(axis=1) > 0]
    meta = pd.DataFrame({"condition": [label_a] * len(a_cols) + [label_b] * len(b_cols)}, index=cols)
    dds = DeseqDataSet(counts=c.T, metadata=meta, design="~condition", quiet=True, n_cpus=NCPU)
    dds.deseq2()
    st = DeseqStats(dds, contrast=["condition", label_a, label_b], quiet=True, n_cpus=NCPU)
    st.summary()
    return st.results_df


def n_sig(res, padj_col="padj", alpha=0.05, lfc_col=None, lfc_min=None):
    m = res[padj_col] < alpha
    if lfc_min is not None:
        m = m & (res[lfc_col].abs() >= lfc_min)
    return int(m.fillna(False).sum())


def log(msg, fh=None):
    print(msg)
    sys.stdout.flush()
