"""For selected samples: top genes (nuisance-normalised CPM) and nearest individual samples (Pearson of log2 CPM over 3000 most tissue-variable genes, other studies only).
Usage: 15_sample_neighbours.py targets.tsv"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
cm=np.asarray(cpm); L=np.log2(cm+1)
cl=sorted(set(sm.cls)-{'cells','tumor'})
CM=np.stack([L[sm.cls==c].mean(axis=0) for c in cl])
score=CM.var(axis=0)*(np.expm1(CM).max(axis=0)>10)
sel=np.argsort(-score)[:3000]
Z=L[:,sel]; Z=Z-Z.mean(1,keepdims=True); Z/=np.linalg.norm(Z,axis=1,keepdims=True)
for l in open(sys.argv[1]).read().strip().split('\n'):
    st,samp=l.split('\t')
    i=sm.index[(sm.study==st)&(sm['sample']==samp)][0]
    c=Z@Z[i]
    ok=(sm.study!=st).values
    o=np.argsort(-np.where(ok,c,-9))[:8]
    topg=np.argsort(-cm[i])[:25]
    print(st,samp,'(',sm.cls[i],')')
    print('  top genes:',', '.join('%s %.0f'%(sym.get(genes[j],genes[j]),cm[i][j]) for j in topg))
    print('  nearest samples:',' | '.join('%s:%s r=%.2f'%(sm.study[j],sm['sample'][j][-28:],c[j]) for j in o))
    # same-study nearest (is it still like its own study?)
    ok2=((sm.study==st)&(sm.index!=i)).values
    o2=np.argsort(-np.where(ok2,c,-9))[:3]
    print('  same-study nearest r:',' '.join('%.2f'%c[j] for j in o2),' (median same-study r=%.2f)'%np.median(c[ok2]))
