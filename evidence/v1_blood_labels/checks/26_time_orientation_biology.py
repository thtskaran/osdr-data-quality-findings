# Which of the two 5-donor groups is the EARLY (6 h) group? Group A = physical sets P1-P4,P9 ; group B = P5-P8,P10. Independent biological anchors (a priori gene lists).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
D=pd.read_csv(OUT+'20_merged_152.csv',index_col=0)
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl'); Q=Q[D.index]
A=D.phys_set.isin(['P1','P2','P3','P4','P9']); B=~A
ctrl=D.proposed_dose_gy.astype(str)=='0.0'
lists={'immediate-early / handling-induced (expected higher EARLY)':['FOS','FOSB','JUN','JUNB','EGR1','EGR2','EGR3','IER2','IER3','DUSP1','DUSP2','ATF3','NR4A1','NR4A2','ZFP36','KLF4'],
 'neutrophil-lineage (expected to decline with culture time)':['FCGR3B','CXCR2','CSF3R','S100A8','S100A9','FPR1','MNDA','NCF2','CXCL8','SELL'],
 'T/B-lymphocyte (expected to rise in share as neutrophils decay)':['CD3E','CD3D','CD3G','CD79A','CD79B','MS4A1','IL7R','LCK','CD2','CD247']}
rows=[]
for name,gl in lists.items():
    for gname in gl:
        ix=sym[sym==gname].index
        if len(ix)==0: continue
        v=Q.loc[ix].mean(axis=0)
        a=v[A&ctrl]; b=v[B&ctrl]
        rows.append((name.split(' (')[0],gname,round(a.mean(),2),round(b.mean(),2),round(b.mean()-a.mean(),2),round(stats.ttest_ind(b,a,equal_var=False).pvalue,4)))
R=pd.DataFrame(rows,columns=['class','gene','mean_log2_groupA(P1-4,P9) controls','mean_log2_groupB(P5-8,P10) controls','B-A','p'])
print(R.to_string())
for c,g in R.groupby('class'):
    print(c,': mean(B-A)=',round(g['B-A'].mean(),2),' genes lower in B:',int((g['B-A']<0).sum()),'of',len(g))
# use all arrays (5 doses) as well for IEG
