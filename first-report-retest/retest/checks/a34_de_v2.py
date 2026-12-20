# Thresholds fixed in advance: padj<0.05 (BH, PyDESeq2 default), genes with total count>=10, design ~condition, rounded RSEM expected counts.
import pandas as pd, numpy as np, sys, json, warnings
warnings.filterwarnings('ignore')
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
PREF=int(sys.argv[2]) if len(sys.argv)>2 else 9
ALPHA=float(sys.argv[3]) if len(sys.argv)>3 else 0.05
D='data/'
def run(osd,drop,a,b,tag):
    u=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
    st=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
    st=st.drop([s for s in st.index if any(s.endswith(d) for d in drop)])
    cnt=u[st.index].round().astype(int).T
    cnt=cnt.loc[:,cnt.sum()>PREF]
    md=pd.DataFrame({'condition':st['condition'].astype(str)},index=st.index)
    dds=DeseqDataSet(counts=cnt,metadata=md,design='~condition',quiet=True,n_cpus=2)
    dds.deseq2()
    ds=DeseqStats(dds,contrast=['condition',a,b],alpha=ALPHA,quiet=True,n_cpus=2); ds.summary()
    r=ds.results_df
    n=int((r.padj<0.05).sum())
    print('pref',PREF,'alpha',ALPHA,osd,tag,'samples',len(st),'genes',cnt.shape[1],'padj<0.05:',n,flush=True)
    r.to_csv(f'downloads/de_{osd}_{tag}_p{PREF}_a{ALPHA}.csv')
    return r
if sys.argv[1]=='244':
    a='Space.Flight....30.day...On.Earth...Upon.euthanasia'; b='Ground.Control....30.day...On.Earth...Upon.euthanasia'
    run(244,[],a,b,'all')
    run(244,['LAR_Rep3_F4','LAR_Rep7_F8'],a,b,'minus2')
    run(244,['LAR_Rep3_F4','LAR_Rep7_F8','LAR_Rep4_F5','LAR_Rep2_F2'],a,b,'minus4')
else:
    a='Space.Flight'; b='Ground.Control'
    run(515,[],a,b,'all')
    run(515,['FLT_F7','FLT_F8','FLT_F9'],a,b,'minus3')
