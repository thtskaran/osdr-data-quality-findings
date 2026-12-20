# Third derivation, A3/A4. Settings fixed before running:
# group factor = NASA SampleTable 'condition'; counts = RSEM unnormalised rounded; keep genes with rowSum>10;
# variants: ERCC dropped (original script) vs kept (the re-test); independent-filter alpha 0.1 (DESeq2 default, NASA) vs 0.05; count threshold on padj<0.05.
import pandas as pd, numpy as np, sys, warnings, glob
warnings.filterwarnings('ignore')
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats
D='data/'
osd=sys.argv[1]
def load(o):
    u=pd.read_csv(glob.glob(D+f'OSD-{o}/GLDS-{o}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
    st=pd.read_csv(D+f'OSD-{o}/GLDS-{o}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
    return u,st
u,st=load(osd)
if osd=='244':
    a='Space.Flight....30.day...On.Earth...Upon.euthanasia'; b='Ground.Control....30.day...On.Earth...Upon.euthanasia'
    scen={'all':[],'minus2':['LAR_Rep3_F4','LAR_Rep7_F8'],'minus4':['LAR_Rep3_F4','LAR_Rep7_F8','LAR_Rep4_F5','LAR_Rep2_F2']}
else:
    a='Space.Flight'; b='Ground.Control'
    scen={'all':[],'minus3':['FLT_F7','FLT_F8','FLT_F9'],'minus2_F7F8':['FLT_F7','FLT_F8']}
for sn,drop in scen.items():
    s=st.drop([x for x in st.index if any(x.endswith(d) for d in drop)])
    for ercc in ('drop','keep'):
        c=u[s.index].round().astype(int)
        if ercc=='drop': c=c[~c.index.astype(str).str.startswith('ERCC')]
        c=c[c.sum(axis=1)>10]
        md=pd.DataFrame({'condition':s['condition'].astype(str)},index=s.index)
        dds=DeseqDataSet(counts=c.T,metadata=md,design='~condition',quiet=True,n_cpus=1)
        dds.deseq2()
        for al in (0.1,0.05):
            ds=DeseqStats(dds,contrast=['condition',a,b],alpha=al,quiet=True,n_cpus=1); ds.summary()
            r=ds.results_df
            print(osd,sn,'ERCC',ercc,'alpha',al,'samples',len(s),'genes',c.shape[0],'sig05',int((r.padj<0.05).sum()),flush=True)
