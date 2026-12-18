import pandas as pd, numpy as np
d=pd.read_csv('data/OSD-771/GLDS-674_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(d.shape); print(d.index[:5].tolist())
tot=d.sum(); print('total counts per sample (median)',tot.median())
ercc=d.index.str.startswith('ERCC'); print('ERCC fraction median',(d[ercc].sum()/tot).median())
nn=d.loc['ENSMUSG00000025453']; print('Nnt counts median',nn.median(),'CPM',(nn/tot*1e6).median())
top=d.median(axis=1).sort_values(ascending=False).head(8); print(top)
# is Nnt in annotation under another id?
sym=[c for c in pd.read_csv('data/OSD-771/GLDS-674_rna_seq_differential_expression_GLbulkRNAseq.csv',nrows=3).columns][:8]; print(sym)
de=pd.read_csv('data/OSD-771/GLDS-674_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL','BASEMEAN'] if False else None)
print(de.columns[:10].tolist())
c=[x for x in de.columns if 'SYMBOL' in x.upper()]
if c: print(de[de[c[0]]=='Nnt'].iloc[:,:8])
