"""Run the mixture model on every mouse RNA-seq sample (leave-own-study-out references). Output estimates_all.csv"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd, time
from tilib import *
sm,cpm,genes,sym=load()
mk=pd.read_csv(X+'markers_final.csv')
gi={g:i for i,g in enumerate(genes)}
gidx=[gi[g] for g in mk.ensembl]
print(len(gidx),'marker genes')
M=Model(sm,cpm,gidx)
Y=np.asarray(cpm[:,gidx])
rows=[]
cache={}
t0=time.time()
for i,r in sm.iterrows():
    key=(r.cls,r.study)
    if key not in cache: cache[key]=M.design(r.cls,exclude=(r.study,))
    names,Rm=cache[key]
    b=wnnls(Y[i],Rm)
    fo,d=fractions(names,b,r.cls)
    row=dict(study=r.study,sample=r['sample'],cls=r.cls,foreign=fo)
    for t in MARKER_TISSUES: row['f_'+t]=d.get(t,0.0)
    # also fraction of non-marker home class
    row['f_home']=d.get(fam(r.cls),0.0)
    # goodness of fit: weighted correlation of log profile
    fit=Rm@b
    row['r_log']=np.corrcoef(np.log2(Y[i]+1),np.log2(fit+1))[0,1]
    rows.append(row)
E=pd.DataFrame(rows)
E.to_csv(X+'estimates_all.csv',index=False)
print(time.time()-t0)
print(E.groupby('cls').foreign.describe(percentiles=[.5,.9,.99]).round(4).to_string())
