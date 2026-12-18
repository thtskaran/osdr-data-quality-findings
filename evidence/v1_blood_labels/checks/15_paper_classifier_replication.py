# Does the paper's analysis (nearest-centroid classifier on the published 74-sequence signature, leave-one-out) work with the deposited labels, or only with corrected labels?
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
SIG=['GNG7','VWCE','MYC','LY9','RASGRP2','TCF3','GDF15','APOBEC3H','FDXR','ISG20L1','CD70','TNFSF4','MDM2','IL21R','DRAM','IER5','PLK3','MGAT3','ANKRA2','BTG3','UROD','TM7SF3','PPM1D','METTL7A','ANXA4','PTP4A1','ARHGEF3','C11orf24','EI24','ASCC3','TRIAP1','SLC7A6','CDKN1A','CCNG1','TRIM22','SESN1','DCP1B','XPC','BBC3','PHPT1','TNFRSF10B','BAX','RPS27L','FBXO22','TMEM30A','POLH','GADD45A','PCNA','PLK2','GLS2','DDB2','ASTN2','SLC4A11','ZMAT3','C8orf38','ACTA2','MAMDC4','LIG1','ZNF337']
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
T=pd.read_csv(OUT+'11_reconstruct_152.csv',index_col=0); Q=Q[T.index]
sel=sym[sym.isin(SIG)].index
print('signature symbols',len(SIG),'found as probes:',len(sel),'distinct symbols',sym.loc[sel].nunique())
X=Q.loc[sel].values.astype(float); X=X-np.median(X,axis=1,keepdims=True)   # median-centred by gene (as BRB-ArrayTools NC)
def loo_nc(X,labels):
    labels=np.asarray(labels); n=X.shape[1]; pred=np.empty(n,dtype=labels.dtype)
    for i in range(n):
        tr=np.arange(n)!=i; cls=np.unique(labels[tr]); cen=np.stack([X[:,tr&(labels==c)].mean(1) for c in cls],1)
        d=((X[:,[i]]-cen)**2).sum(0); pred[i]=cls[np.argmin(d)]
    return pred
def four(lab): return np.where(np.asarray(lab)>=5,5.0,np.asarray(lab))
res={}
for name,lab in [('deposit labels',T.dose_label.values),('reconstructed doses',T.dose_inferred.values)]:
    p5=loo_nc(X,lab); p4=loo_nc(X,four(lab))
    res[name]=(float((p5==lab).mean()),float((p4==four(lab)).mean()))
    print(name,'| 5-class LOO accuracy',round(res[name][0],3),'| 4-class (0,0.5,2,5-8) accuracy',round(res[name][1],3))
# null: permute deposit labels within donor-set (as labelled blocks) many times
rng=np.random.default_rng(0); accs=[]
for _ in range(200):
    lab=T.dose_label.values.copy(); 
    lab=rng.permutation(lab); accs.append((loo_nc(X,lab)==lab).mean())
print('random label permutation 5-class accuracy: mean',round(np.mean(accs),3),'max',round(np.max(accs),3))
print('paper reports: 5-class 78% (39/50 correct; errors only 5<->8 and one 2->5), 4-class 98% (49/50)')
