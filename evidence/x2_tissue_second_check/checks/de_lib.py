"""Re-implementation of NASA's DESeq2 step (GeneLab NF_RCP-F  Perform_DGE.Rmd) with pydeseq2.
NASA: tximport(RSEM) -> DESeqDataSetFromTximport(design=~condition, one factor = all Factor Values pasted) ->
      drop genes with rowSums(counts) <= 10 ; drop ERCC ; DESeq() (Wald, default size factors 'ratio', parametric dispersion, Cook's refit) ;
      results(contrast=c('condition', numerator, denominator))   [alpha default 0.1 for independent filtering; no lfcShrink; no lfcThreshold]
Differences that cannot be removed here: tximport length offsets (avgTxLength) are not in the published tables, so
pydeseq2 is run on the rounded RSEM expected counts without a gene-length offset."""
import sys, os, glob, warnings
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
warnings.filterwarnings("ignore")

def load_study(osd):
    cnt = load_counts(osd, "RSEM")
    st = pd.read_csv(dpath(osd, "*SampleTable*GLbulkRNAseq.csv"), index_col=0)["condition"]
    con = pd.read_csv(dpath(osd, "*contrasts_GLbulkRNAseq.csv"), index_col=0)
    # tximport rounds; DESeqDataSetFromTximport does round(counts)
    cnt = cnt[st.index]
    return cnt, st, con

def prefilter(cnt):
    cnt = cnt[~cnt.index.astype(str).str.startswith("ERCC")]
    return cnt[cnt.sum(axis=1) > 10]   # NASA: rowSums(counts(dds)) > 10 (on rounded counts)

def run_deseq(cnt, cond, contrasts, alpha=0.1, n_cpus=2, refit_cooks=True):
    """cnt genes x samples (raw); cond Series sample->group; contrasts list of (num,den). Returns dict contrast -> results_df."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    c = np.rint(cnt).astype(int)
    c = prefilter(c)
    meta = pd.DataFrame({"condition": cond.loc[c.columns].values}, index=c.columns)
    dds = DeseqDataSet(counts=c.T, metadata=meta, design="~condition", refit_cooks=refit_cooks, n_cpus=n_cpus, quiet=True)
    dds.deseq2()
    out = {}
    for num, den in contrasts:
        ds = DeseqStats(dds, contrast=["condition", num, den], alpha=alpha, quiet=True, n_cpus=n_cpus)
        ds.summary()
        out[(num, den)] = ds.results_df.copy()
    return out

def nasa_contrast(osd, num, den, con=None):
    """Return NASA table columns (log2fc, p, padj) for contrast between condition names `num` and `den`."""
    f = dpath(osd, "*differential_expression_GLbulkRNAseq.csv")
    hdr = pd.read_csv(f, nrows=0).columns
    if con is None:
        con = pd.read_csv(dpath(osd, "*contrasts_GLbulkRNAseq.csv"), index_col=0)
    name = None
    for cn in con.columns:
        if con.loc[con.index[0], cn] == num and con.loc[con.index[1], cn] == den:
            name = cn
    if name is None:
        raise KeyError((num, den))
    cols = ["ENSEMBL", "SYMBOL", "Log2fc_" + name, "P.value_" + name, "Adj.p.value_" + name]
    d = pd.read_csv(f, usecols=cols).set_index("ENSEMBL")
    d.columns = ["SYMBOL", "log2fc", "pvalue", "padj"]
    return d, name

def compare(nasa, mine):
    j = nasa.join(mine[["log2FoldChange", "pvalue", "padj"]], how="inner", rsuffix="_py")
    ok = j.log2fc.notna() & j.log2FoldChange.notna()
    from scipy.stats import spearmanr, pearsonr
    r = dict(n_nasa=int(nasa.log2fc.notna().sum()), n_py=int(mine.log2FoldChange.notna().sum()), n_both=int(ok.sum()),
             pearson_lfc=pearsonr(j.log2fc[ok], j.log2FoldChange[ok])[0],
             spearman_lfc=spearmanr(j.log2fc[ok], j.log2FoldChange[ok])[0],
             median_abs_lfc_diff=float((j.log2fc[ok] - j.log2FoldChange[ok]).abs().median()))
    both = j.padj.notna() & j.padj_py.notna()
    r["spearman_logp"] = spearmanr(-np.log10(j.pvalue[both].clip(1e-300)), -np.log10(j.pvalue_py[both].clip(1e-300)))[0]
    for thr in (0.05, 0.1):
        a = set(j.index[j.padj < thr]); b = set(j.index[j.padj_py < thr])
        r[f"nasa_sig_padj<{thr}"] = int((nasa.padj < thr).sum()); r[f"py_sig_padj<{thr}"] = int((mine.padj < thr).sum())
        r[f"overlap_{thr}"] = len(a & b); r[f"jaccard_{thr}"] = len(a & b) / max(1, len(a | b))
    return r, j
