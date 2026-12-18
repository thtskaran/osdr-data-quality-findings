"""Shared functions: reference profiles from labelled samples, marker curation, weighted NNLS mixture estimate."""
import numpy as np, pandas as pd
from scipy.optimize import nnls
ROOT='<project>'
X=ROOT+'/external/verification/v2_tissue_identity/'
MARKER_TISSUES=['thymus','heart','liver','muscle','brain','kidney','colon','lung','spleen','adipose','blood']
REG={'thymus':['thymus'],'heart':['heart'],'liver':['liver'],'muscle':['muscle','soleus'],
     'brain':['brain','cerebrum','hippocampus','cerebellum'],'kidney':['kidney'],'colon':['colon','cecum'],'lung':['lung'],'spleen':['spleen'],
     'adipose':['wat','bat','mammary'],'blood':['blood']}
FAM={'wat':'adipose','bat':'adipose','mammary':'adipose','soleus':'muscle','muscle':'muscle','cerebellum':'brain','hippocampus':'brain','cerebrum':'brain','brain':'brain','retina':'eye','eye':'eye','cecum':'colon'}
def fam(c): return FAM.get(c,c)

def load():
    sm=pd.read_csv(X+'samples_meta.csv')
    cpm=np.load(X+'cpm2.npy',mmap_mode='r')
    genes=np.load(X+'counts/universe.npy')
    sym=pd.read_csv(X+'symbols.csv',index_col=0).iloc[:,0]
    return sm,cpm,genes,sym

class Model:
    """features = marker genes (index into the gene universe). Profiles are per (class, study) medians of CPM on the features."""
    def __init__(self,sm,cpm,gidx):
        self.sm=sm; self.gidx=np.asarray(gidx)
        self.prof={}
        for (c,s),g in sm.groupby(['cls','study']):
            self.prof[(c,s)]=np.median(np.asarray(cpm[g.index.values][:,self.gidx]),axis=0)
        self.classes=sorted(set(k[0] for k in self.prof))
    def ref(self,c,exclude=()):
        ss=[k for k in self.prof if k[0]==c and k[1] not in exclude]
        if not ss: ss=[k for k in self.prof if k[0]==c]
        if not ss: return None
        return np.median(np.stack([self.prof[k] for k in ss]),axis=0)
    def design(self,home_cls,exclude=()):
        names=[]; cols=[]
        for t in MARKER_TISSUES:
            for c in REG[t]:
                r=self.ref(c,exclude)
                if r is not None: names.append(c); cols.append(r)
        if home_cls not in names:
            r=self.ref(home_cls,exclude)
            if r is not None: names.append(home_cls); cols.append(r)
        return names,np.stack(cols,axis=1)
    def estimate(self,y,home_cls,exclude=(),design=None):
        names,Rm=design if design is not None else self.design(home_cls,exclude)
        b=wnnls(y,Rm)
        return names,b

def wnnls(y,Rm,iters=3):
    w=np.ones_like(y)
    for _ in range(iters):
        sw=np.sqrt(w)
        b,_=nnls(Rm*sw[:,None],y*sw)
        w=1.0/(0.5+Rm@b)
    return b

def fractions(names,b,home_cls):
    s=b.sum()
    d={}
    if s<=0: return 0.0,d
    for n,v in zip(names,b/s): d[fam(n)]=d.get(fam(n),0)+v
    hf=fam(home_cls)
    return sum(v for k,v in d.items() if k!=hf),d

def bar(home_family,F):
    """Detection bar for foreign family F in a sample of home family H (fraction of RNA).
    0.10 default (artificial mixtures: 99% detected at 10%, ~0% false positives on pure samples).
    Raised where the 'foreign' marker set is also carried by resident cells of the home tissue:
      lymphoid markers (thymus T-cell set, spleen B-cell set) in tissues that carry resident lymphocytes (colon, cecum, lung, spleen, thymus, bone marrow, blood, mammary);
      0.20 for adipose-vs-anything in a loosely attached fat pad setting (0.15)."""
    immune_homes={'colon','cecum','lung','spleen','thymus','bone_marrow','blood','adipose'}
    if F in ('thymus','spleen') and home_family in immune_homes: return 0.20
    if F=='adipose': return 0.15
    return 0.10
