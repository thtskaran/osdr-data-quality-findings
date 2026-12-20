# A5 third derivation. Settings fixed before run: group factor from SampleTable, rounded RSEM counts, rowSum>10,
# ERCC dropped vs kept; independent-filter alpha 0.1 vs 0.05; count padj<0.05; gained/lost sets reported.
import pandas as pd, sys, warnings
warnings.filterwarnings('ignore')
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
D='data/OSD-576/'
u=pd.read_csv(D+'GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
st=pd.read_csv(D+'GLDS-570_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
cons=[('Space.Flight','Ground.Control'),('Space.Flight','Vivarium.Control'),('Ground.Control','Vivarium.Control')]
res={}
for ercc in ('drop','keep'):
  for tag,drop in [('all',[]),('noV1',['RR23_R-TA_VIV_V1'])]:
    s=st.drop(drop); c=u[s.index].round().astype(int)
    if ercc=='drop': c=c[~c.index.astype(str).str.startswith('ERCC')]
    c=c[c.sum(axis=1)>10]
    dds=DeseqDataSet(counts=c.T,metadata=pd.DataFrame({'condition':s.condition.astype(str)}),design='~condition',quiet=True,n_cpus=1); dds.deseq2()
    for al in (0.1,0.05):
      for a,b in cons:
        ds=DeseqStats(dds,contrast=['condition',a,b],alpha=al,quiet=True,n_cpus=1); ds.summary()
        res[(ercc,al,tag,a,b)]=set(ds.results_df.index[ds.results_df.padj<.05])
for ercc in ('drop','keep'):
  for al in (0.1,0.05):
    for a,b in cons:
      x=res[(ercc,al,'all',a,b)]; y=res[(ercc,al,'noV1',a,b)]
      print('ERCC',ercc,'alpha',al,a,'v',b,'all',len(x),'noV1',len(y),'net',len(y)-len(x),'gained',len(y-x),'lost',len(x-y),flush=True)
