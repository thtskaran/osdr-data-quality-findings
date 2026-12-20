import pandas as pd, numpy as np, warnings
warnings.filterwarnings('ignore')
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
D='data/OSD-576/'
u=pd.read_csv(D+'GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
st=pd.read_csv(D+'GLDS-570_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
for tag,drop in [('all',[]),('minusV1',['RR23_R-TA_VIV_V1'])]:
    s=st.drop(drop)
    cnt=u[s.index].round().astype(int).T; cnt=cnt.loc[:,cnt.sum()>=10]
    dds=DeseqDataSet(counts=cnt,metadata=pd.DataFrame({'condition':s.condition.astype(str)}),design='~condition',quiet=True,n_cpus=2); dds.deseq2()
    for a,b in [('Space.Flight','Ground.Control'),('Space.Flight','Vivarium.Control'),('Ground.Control','Vivarium.Control')]:
        ds=DeseqStats(dds,contrast=['condition',a,b],quiet=True,n_cpus=2); ds.summary()
        print(tag,a,'v',b,'n',len(s),'padj<0.05',int((ds.results_df.padj<0.05).sum()),flush=True)
