"""Exploratory 'what is it' for flagged samples: weighted NNLS on 3000 tissue-variable genes against ALL class references (leave-own-study-out),
 plus top expressed genes. Not used for flagging, only to name the unknown component."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
cm=np.asarray(cpm)
classes=sorted(set(sm.cls)-{'cells','tumor'})
# gene selection: variance of log2 class-mean profiles, expressed
prof={}
for (c,s),g in sm.groupby(['cls','study']):
    prof[(c,s)]=np.median(cm[g.index.values],axis=0)
CM=np.stack([np.mean([v for (c,s),v in prof.items() if c==cl],axis=0) for cl in classes])
lv=np.log2(CM+1); score=lv.var(axis=0)*(CM.max(axis=0)>20)
gidx=np.argsort(-score)[:3000]
def ref(c,excl):
    ss=[v for (cc,s),v in prof.items() if cc==c and s not in excl]
    if not ss: ss=[v for (cc,s),v in prof.items() if cc==c]
    return np.median(np.stack(ss),axis=0)[gidx]
targets=[l.split('\t') for l in open(sys.argv[1]).read().strip().split('\n')] if len(sys.argv)>1 else []
out=[]
for st,samp in targets:
    i=sm.index[(sm.study==st)&(sm['sample']==samp)][0]
    y=cm[i][gidx]
    Rm=np.stack([ref(c,(st,)) for c in classes],axis=1)
    b=wnnls(y,Rm)
    p=b/b.sum()
    top=sorted(zip(classes,p),key=lambda x:-x[1])[:6]
    # fit quality
    fit=Rm@b
    cor=np.corrcoef(np.log2(y+1),np.log2(fit+1))[0,1]
    topg=np.argsort(-cm[i])[:20]
    print(st,samp,'cls=',sm.cls[i],'logcor=%.3f'%cor)
    print('   wide NNLS:',', '.join('%s %.3f'%t for t in top))
    print('   top genes:',', '.join('%s %.0f'%(sym.get(genes[j],genes[j]),cm[i][j]) for j in topg))
