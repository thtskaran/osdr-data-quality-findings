# Are the two same-organ triplets of OSD-217 two different conditions (as in a 2x2 design) or exchangeable replicates?
import pandas as pd, numpy as np, itertools
from scipy import stats
raw=pd.read_csv('data/OSD-217/GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
cpm=raw/raw.sum()*1e6; keep=(cpm>1).sum(axis=1)>=3; lc=np.log2(cpm+1)[keep]
A=['Atha_Ws_root_FLT_Rep%d'%i for i in (1,2,3)]; B=['Atha_Ws_leaf_FLT_Rep%d'%i for i in (1,2,3)]
C=['Atha_Ws_root_GC_Rep%d'%i for i in (1,2,3)]; D=['Atha_Ws_leaf_GC_Rep%d'%i for i in (1,2,3)]
def stat(six,comb):
    x=six[list(comb)]; y=[c for c in six if c not in x.__class__(x) ] if False else None
for name,six in (('leaf-type libraries (labelled root_FLT + leaf_FLT)',A+B),('root-type libraries (labelled root_GC + leaf_GC)',C+D)):
    X=lc[six]; res=[]
    for comb in itertools.combinations(range(6),3):
        if 0 not in comb: continue
        g1=[six[i] for i in comb]; g2=[s for s in six if s not in g1]
        t,p=stats.ttest_ind(X[g1],X[g2],axis=1,equal_var=True)
        n001=int((p<0.001).sum()); n01=int((p<0.01).sum())
        res.append((n001,n01,g1))
    res.sort(key=lambda r:-r[0])
    real=[r for r in res if set(r[2])==set(six[:3]) or set(r[2])==set(six[3:])][0]
    print(name); print('  number of genes with p<0.001 for each of the 10 possible 3-v-3 splits (descending):',[r[0] for r in res]); print('  the labelled split (the two original triplets) gives',real[0],'; rank',[r[0] for r in res].index(real[0])+1,'of 10')
    # PCA separation
    Z=X.sub(X.mean(axis=1),axis=0); u,s,vt=np.linalg.svd(Z.T.values,full_matrices=False); pcs=pd.DataFrame(u[:,:2]*s[:2],index=six,columns=['PC1','PC2'])
    print('  PC1/PC2 scores within these six libraries:'); print(pcs.round(1).to_string())
