import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
cm=np.asarray(cpm)
# genes with no symbol that are among top-30 in at least 20 samples, and genes with max CPM > 30000
top=np.argsort(-cm,axis=1)[:,:12]
from collections import Counter
c=Counter(genes[j] for row in top for j in row)
print('most frequent top-12 genes (id, symbol, n samples, median CPM, 99pct CPM):')
for g,n in c.most_common(40):
    j=list(genes).index(g)
    print(g,sym.get(g,'NA'),n,round(float(np.median(cm[:,j])),1),round(float(np.percentile(cm[:,j],99)),1))
mx=cm.max(axis=0)
print('\ngenes max CPM>30000 :')
for j in np.where(mx>30000)[0]:
    print(genes[j],sym.get(genes[j],'NA'),round(float(mx[j])),round(float(np.median(cm[:,j])),1))
