# A10 third derivation. Rule before run: Y genes = every gene in the OSD-719 table whose SYMBOL is Ddx3y, Kdm5d, Eif2s3y, Uty (ids looked up by symbol, not typed);
# CPM = RSEM unnormalised count / column sum *1e6 (all rows, as the original). Spread = std/mean of bytes per read, population (ddof 0) and sample (ddof 1), and (max-min)/mean.
import pandas as pd, numpy as np
D='data/OSD-719/'
de=pd.read_csv(D+'GLDS-641_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')
ids={s:de.index[de.SYMBOL==s].tolist() for s in ['Ddx3y','Kdm5d','Eif2s3y','Uty','Zfy1','Zfy2']}
print(ids)
u=pd.read_csv(D+'GLDS-641_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
cpm=u/u.sum()*1e6
for name,g in [('3 genes (no Uty)',ids['Ddx3y']+ids['Kdm5d']+ids['Eif2s3y']),('4 genes',ids['Ddx3y']+ids['Kdm5d']+ids['Eif2s3y']+ids['Uty']),('the re-test Uty id ENSMUSG00000015611 present?',[])]:
    if g: print(name,cpm.loc[[x for x in g if x in cpm.index]].sum().round(1).to_dict())
print('ENSMUSG00000015611 in table:','ENSMUSG00000015611' in u.index)
run=np.array([42.2,42.3,45.5,38.9,45.3,44.9,43.3,43.7,44.3,45.8,44.1,44.4]); asy=np.array([42.2,42.3,45.5,38.9,65.2,31.5,48.1,70.5,46.4,35.3,39.0,34.5])
for n,v in [('run sheet',run),('assay table',asy)]:
    print(n,'cv ddof0 %.3f ddof1 %.3f range/mean %.3f'%(v.std()/v.mean(),v.std(ddof=1)/v.mean(),(v.max()-v.min())/v.mean()))
