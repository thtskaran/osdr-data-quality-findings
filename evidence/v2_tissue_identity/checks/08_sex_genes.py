"""Sex-gene check on every sample: log2 CPM of Xist (female) and of Y-linked genes Ddx3y, Eif2s3y, Kdm5d, Uty (male). Compared with recorded sex.
Output sexgenes_all.csv"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
s2e={v:k for k,v in sym.items()}
want=['Xist','Ddx3y','Eif2s3y','Kdm5d','Uty','Tsix','Nnt']
idx={g:list(genes).index(s2e[g]) for g in want if g in s2e}
print(idx)
D=sm[['study','sample','cls','sex','strain']].copy()
for g,i in idx.items(): D[g]=np.asarray(cpm[:,i])
D['Y_sum']=D[['Ddx3y','Eif2s3y','Kdm5d','Uty']].sum(axis=1)
D.to_csv(X+'sexgenes_all.csv',index=False)
# per study: separation
for s,g in D.groupby('study'):
    x=g.Xist; y=g.Y_sum
    # call genetic sex: female if Xist>Y_sum*? use log ratio
    pass
print(D.groupby(['sex']).agg(xist_med=('Xist','median'),y_med=('Y_sum','median'),n=('Xist','size')))
