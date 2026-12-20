"""Shared helpers for the x7 checks.

Stated method for gene counts (the "check method"): pydeseq2 0.7 (a Python port of DESeq2) on NASA's published RSEM
unnormalised gene counts (GLbulkRNAseq files), rounded to integers; median-of-ratios size factors; parametric
dispersion trend; Wald test; Benjamini-Hochberg; independent filtering and Cooks filtering on (defaults);
a gene is "reported" when padj < 0.05. NASA's own pipeline uses DESeq2 through tximport with per-gene length
offsets, which the published counts do not carry, so these counts are expected to differ somewhat from NASA's;
only comparisons of the check method with itself are used to judge the effect of including or excluding samples.

Equal-split test: for a group of 2k samples, every split into k against k (C(2k,k)/2 distinct splits) is scored
by (a) PERMANOVA pseudo-F on Euclidean distances between samples in log2(normalised count + 1) over the genes
that pass the expression filter, and (b) the number of genes reported by the check method for that split. The suspect
split's rank among all splits gives an exact permutation p-value (rank / number of splits); the smallest
attainable p-value is 1 / number of splits.
"""
import itertools
import os
import numpy as np
import pandas as pd

os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')


def read_counts(path, samples=None):
    df = pd.read_csv(path, index_col=0)
    if samples is not None:
        df = df[samples]
    return df.round().astype(int)


def size_factors(counts):
    """DESeq median-of-ratios size factors; counts genes x samples."""
    c = counts[(counts > 0).all(axis=1)]
    lg = np.log(c.values)
    ref = lg.mean(axis=1, keepdims=True)
    return pd.Series(np.exp(np.median(lg - ref, axis=0)), index=counts.columns)


def expr_filter(counts, min_count=10, min_samples=3):
    return counts[(counts >= min_count).sum(axis=1) >= min_samples]


def log_norm(counts):
    sf = size_factors(counts)
    return np.log2(counts / sf + 1.0)


def pseudo_f(X, labels):
    """PERMANOVA pseudo-F with Euclidean distances. X: samples x features (numpy), labels: list."""
    labels = np.asarray(labels)
    n = X.shape[0]
    groups = np.unique(labels)
    a = len(groups)
    grand = X.mean(axis=0)
    sst = ((X - grand) ** 2).sum()
    ssw = 0.0
    for g in groups:
        Xg = X[labels == g]
        ssw += ((Xg - Xg.mean(axis=0)) ** 2).sum()
    ssb = sst - ssw
    return (ssb / (a - 1)) / (ssw / (n - a))


def equal_splits(samples):
    """All distinct k-vs-k splits of a list of 2k samples (each split listed once)."""
    s = list(samples)
    k = len(s) // 2
    out = []
    first = s[0]
    for comb in itertools.combinations(s, k):
        if first in comb:
            a = list(comb)
            b = [x for x in s if x not in comb]
            out.append((a, b))
    return out


def deseq_count(counts, cond, alt, ref, alpha=0.05, n_cpus=1, return_df=False):
    """counts: genes x samples (int). cond: dict sample->label. Returns number of genes with padj < alpha
    for alt vs ref (and optionally the results table)."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    from pydeseq2.default_inference import DefaultInference
    samples = [s for s in counts.columns if s in cond]
    c = counts[samples]
    c = c[c.sum(axis=1) > 0]
    meta = pd.DataFrame({'condition': [cond[s] for s in samples]}, index=samples)
    inf = DefaultInference(n_cpus=n_cpus)
    dds = DeseqDataSet(counts=c.T, metadata=meta, design='~condition', refit_cooks=True, inference=inf, quiet=True)
    dds.deseq2()
    ds = DeseqStats(dds, contrast=['condition', alt, ref], alpha=alpha, inference=inf, quiet=True)
    ds.summary()
    res = ds.results_df
    n = int((res['padj'] < alpha).sum())
    if return_df:
        return n, res
    return n


def deseq_multi(counts, cond, pairs, alpha=0.05, n_cpus=1):
    """One model fit, several contrasts. pairs: list of (alt, ref). Returns dict (alt, ref) -> n padj < alpha."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    from pydeseq2.default_inference import DefaultInference
    samples = [s for s in counts.columns if s in cond]
    c = counts[samples]
    c = c[c.sum(axis=1) > 0]
    meta = pd.DataFrame({'condition': [cond[s] for s in samples]}, index=samples)
    inf = DefaultInference(n_cpus=n_cpus)
    dds = DeseqDataSet(counts=c.T, metadata=meta, design='~condition', refit_cooks=True, inference=inf, quiet=True)
    dds.deseq2()
    out = {}
    for alt, ref in pairs:
        ds = DeseqStats(dds, contrast=['condition', alt, ref], alpha=alpha, inference=inf, quiet=True)
        ds.summary()
        out[(alt, ref)] = int((ds.results_df['padj'] < alpha).sum())
    return out
