# Test (stated before running): log2(CPM+1) of STAR counts, top 2000 most variable genes, PCA.
# Expectation if labels right: tissue separates samples on PC1 or PC2; each sample's nearest centroid (leave-one-out) = labelled tissue.
import pandas as pd, numpy as np
R='data/OSD-401/'
c=pd.read_csv(R+'GLDS-401_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(c.shape, list(c.columns))
cpm=np.log2(c/c.sum()*1e6+1)
v=cpm.var(axis=1).nlargest(2000).index
X=cpm.loc[v].T; X=X-X.mean()
u,s,vt=np.linalg.svd(X.values,full_matrices=False)
pcs=u*s
lab={}
for i,g in enumerate(c.columns): lab[g]='Gastrocnemius' if i<6 else 'Quadriceps'
import itertools
sm=pd.read_csv(R+'GLDS-401_rna_seq_bulkRNASeq_v1_runsheet.csv')
lab=dict(zip(sm['Sample Name'],sm['Factor Value[Tissue]']))
for k,g in enumerate(c.columns): print(g,lab[g],np.round(pcs[k,:3],1))
# leave-one-out nearest centroid on top 5 PCs
ok=0
for k,g in enumerate(c.columns):
    d={}
    for t in set(lab.values()):
        idx=[j for j,h in enumerate(c.columns) if lab[h]==t and j!=k]
        d[t]=np.linalg.norm(pcs[k,:5]-pcs[idx,:5].mean(0))
    p=min(d,key=d.get); ok+=(p==lab[g]); print(g,lab[g],p)
print('LOO correct',ok,'of',len(c.columns))
