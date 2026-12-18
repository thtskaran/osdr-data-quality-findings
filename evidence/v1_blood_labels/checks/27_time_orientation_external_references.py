# Which group (A = P1-4,P9 ; B = P5-8,P10) resembles an externally known 6 h reference (OSD-155, 2010, 24 donors) and a known 48 h reference (OSD-157 48 h arrays)?
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
D=pd.read_csv(OUT+'20_merged_152.csv',index_col=0)
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); Q=Q[D.index]
A=D.phys_set.isin(['P1','P2','P3','P4','P9']).values; B=~A
ctrl=(D.proposed_dose_gy.astype(str)=='0.0').values
# gene-wise A vs B on controls only (no dose effect)
muA=Q.loc[:,A&ctrl].mean(axis=1); muB=Q.loc[:,B&ctrl].mean(axis=1)
t=stats.ttest_ind(Q.loc[:,B&ctrl].values,Q.loc[:,A&ctrl].values,axis=1,equal_var=False).statistic
t=pd.Series(t,index=Q.index); diff=(muB-muA)
# references: control arrays
def ref_means(M):  return M.mean(axis=1)
# OSD-155 NASA table controls (dose 0)
T=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=rows[0]
dose={r[1]:float(r[h.index('Factor Value[Absorbed Radiation Dose]')]) for r in rows[1:]}
c155=[c for c in T.columns if c.endswith('extract 1') and dose[c]==0]
X155=T.drop_duplicates('ProbeName').set_index('ProbeName')[c155].astype(float).mean(axis=1)
# OSD-157 48h controls
P='external/verification/v1_blood_labels/parsed/raw44201_48h'
d=np.load(P+'_signal.npz'); sig=d['signal'].astype(float); gsm=[x.split('_')[0] for x in d['gsm']]
pr=pd.read_csv(P+'_probes.tsv',sep='\t'); m=(pr.ControlType==0).values; pn=pr.ProbeName.values
X=pd.DataFrame(np.log2(np.maximum(sig[m],16.0)),index=pn[m],columns=gsm).groupby(level=0).mean(); Q48=pd.DataFrame(quantile_norm(X.values),index=X.index,columns=X.columns)
E=pd.read_csv(OUT+'13_osd157_48h_per_array.csv',index_col=0); c48=[g for g in Q48.columns if E.loc[g,'file_dose']==0]
X48=Q48[c48].mean(axis=1)
for thr in (6,8,10):
    sel=t.index[(t.abs()>thr)]
    mid=(muA+muB)/2
    res=[]
    for name,ref in [('OSD-155 6 h controls (24 donors, 2010)',X155),('OSD-157 48 h controls (5 donors, 2012-13)',X48)]:
        idx=sel.intersection(ref.index)
        ref_c=ref.reindex(idx)-mid.reindex(idx)
        # remove study offset: centre the ref difference over all genes in common
        com=Q.index.intersection(ref.index); off=(ref.reindex(com)-mid.reindex(com)).median()
        ref_c=ref_c-off
        r=stats.spearmanr(ref_c.values,diff.reindex(idx).values)
        res.append((name,len(idx),round(r.statistic,3)))
    print('|t|>',thr,res)
print('interpretation: spearman>0 means the reference moves in the same direction as B relative to A (resembles B); <0 resembles A.')
