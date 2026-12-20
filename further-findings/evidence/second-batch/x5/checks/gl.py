# helpers shared by S4/S5 scripts
import pandas as pd, numpy as np, re, warnings
warnings.filterwarnings("ignore")
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
def load_counts(path, samples=None):
    c=pd.read_csv(path,index_col=0)
    c.columns=[x.strip('"') for x in c.columns]
    if samples is not None: c=c[samples]
    return c.round().astype(int)
def run_de(counts, groups, a, b, min_count=10, min_samples=3, n_cpus=2):
    """groups: pd.Series sample->label. contrast = a vs b (log2FC = a over b). returns results df"""
    keep=[s for s in counts.columns if groups.get(s) in (a,b)]
    cm=counts[keep]
    cm=cm[(cm>=min_count).sum(axis=1)>=min_samples]
    meta=pd.DataFrame({"g":[groups[s] for s in keep]},index=keep)
    dds=DeseqDataSet(counts=cm.T,metadata=meta,design="~g",refit_cooks=True,n_cpus=n_cpus,quiet=True)
    dds.deseq2()
    st=DeseqStats(dds,contrast=["g",a,b],quiet=True,n_cpus=n_cpus)
    st.summary()
    return st.results_df
def ndeg(res,alpha=0.05): return int((res["padj"]<alpha).sum())
