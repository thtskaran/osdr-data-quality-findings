"""Secondary, assumption-light identity check: for every sample, Pearson correlation of log2(CPM+1) over the 3000 most tissue-variable genes
with every (class, study) reference profile of OTHER studies. Reports the best class and its correlation, plus the correlation with the home class.
Output nearest_all.csv"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
L=np.log2(np.asarray(cpm)+1).astype(np.float32)
# per (class,study) median profile
keys=[];P=[]
for (c,s),g in sm.groupby(['cls','study']):
    keys.append((c,s)); P.append(np.median(L[g.index.values],axis=0))
P=np.stack(P)
cls_of=np.array([k[0] for k in keys]); st_of=np.array([k[1] for k in keys])
# tissue-variable genes: variance of class-level means (mean over studies of the class) among classes except cells/tumor
cl=sorted(set(cls_of)-{'cells','tumor'})
CM=np.stack([P[cls_of==c].mean(axis=0) for c in cl])
var=CM.var(axis=0); mean=CM.mean(axis=0)
sel=np.argsort(-var*(mean>2))[:3000]
Ps=P[:,sel]; Ps=(Ps-Ps.mean(1,keepdims=True)); Ps/=np.linalg.norm(Ps,axis=1,keepdims=True)
Ls=L[:,sel]; Ls=Ls-Ls.mean(1,keepdims=True); Ls/=np.linalg.norm(Ls,axis=1,keepdims=True)
C=Ls@Ps.T   # samples x refs
rows=[]
for i,r in sm.iterrows():
    ok=st_of!=r.study
    c=np.where(ok,C[i],-9)
    # best per class
    best={}
    for j in np.argsort(-c)[:40]:
        if c[j]<-5: break
        best.setdefault(cls_of[j],c[j])
    top=sorted(best.items(),key=lambda x:-x[1])
    homec=max([C[i,j] for j in range(len(keys)) if ok[j] and cls_of[j]==r.cls],default=np.nan)
    rows.append(dict(study=r.study,sample=r['sample'],cls=r.cls,best1=top[0][0],cor1=top[0][1],best2=top[1][0] if len(top)>1 else '',cor2=top[1][1] if len(top)>1 else np.nan,cor_home=homec))
N=pd.DataFrame(rows); N.to_csv(X+'nearest_all.csv',index=False)
mis=N[(N.best1!=N.cls)]
print(len(N),'samples;',len(mis),'with a different best class')
print(mis.groupby(['study','cls','best1']).size().to_string())
