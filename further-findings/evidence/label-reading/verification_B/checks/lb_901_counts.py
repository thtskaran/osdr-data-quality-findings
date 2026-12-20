# OSD-901: which GSM do the depositor's own supplementary count columns (Ground-1..3, Space-1..3 in GSE280403_RawCounts.txt.gz) belong to?
# Compare to NASA's STAR unnormalized counts for GSM8596801..806 (current-generation file, GLbulkRNAseq). Max-correlation assignment of columns.
import pandas as pd, numpy as np
R=''
g=pd.read_csv(R+'downloads/GSE280403_RawCounts.txt.gz',sep='\t',index_col=0)
n=pd.read_csv(R+'data/OSD-901/GLDS-730_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(n.columns.tolist()[:8], n.shape, g.shape)
gc=g.drop(columns=['gene_name']); common=gc.index.intersection(n.index); print('common genes',len(common))
a=np.log2(gc.loc[common]+1); b=np.log2(n.loc[common]+1)
C=pd.DataFrame({c:{d:np.corrcoef(a[c],b[d])[0,1] for d in b.columns} for c in a.columns}).T
print(C.round(4)); 
print('exact equal columns (raw counts identical):')
for c in gc.columns:
    for d in n.columns:
        if (gc.loc[common,c].values==n.loc[common,d].values).all(): print(c,'==',d)
print('best NASA sample for each depositor column:'); print(C.idxmax(axis=1))
