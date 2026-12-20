# Test 1: which GSM do the depositor's labelled count columns (Ground-n / Space-n) belong to?
import pandas as pd, numpy as np
dep=pd.read_csv('downloads/rc.gz',sep='\t',index_col=0)
nasa=pd.read_csv('data/OSD-901/GLDS-730_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(dep.shape,nasa.shape, list(nasa.columns))
ids=[i.split('.')[0] for i in nasa.index]
nasa.index=ids
dep2=dep.drop(columns='gene_name'); 
common=dep2.index.intersection(nasa.index); print('common genes',len(common))
d=dep2.loc[common]; n=nasa.loc[common]
print('column sums dep',d.sum().to_dict()); print('column sums NASA',n.sum().to_dict())
ld=np.log2(d+1); ln=np.log2(n+1)
cor=pd.DataFrame({g:{s:np.corrcoef(ld[s],ln[g])[0,1] for s in d.columns} for g in n.columns})
print(cor.round(5).to_string())
# exact equality counts
eq=pd.DataFrame({g:{s:float((d[s].values==n[g].values).mean()) for s in d.columns} for g in n.columns})
print('fraction of genes with identical integer counts'); print(eq.round(3).to_string())
