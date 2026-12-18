import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy.stats import spearmanr
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
D=pd.read_csv(OUT+'20_merged_152.csv',index_col=0)
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
def g1(sy): return Q.loc[sym[sym==sy].index].mean(axis=0)
for s in ['FDXR','DDB2','CDKN1A','GADD45A','BBC3']: D[s]=g1(s).reindex(D.index).round(2)
# per labelled donor block: Spearman of labelled dose vs dose score, and monotone?
rows=[]
for (t,r),g in D.groupby(['time_label','rep']):
    g=g.sort_values('dose_label'); rho=spearmanr(g.dose_label,g.dose_score).statistic
    mono=(np.diff(g.dose_score.values)>0).all()
    rows.append((f'{t}h rep{r} ({g.sex_label.iloc[0]}, {g.age_label.iloc[0]})',round(rho,2),bool(mono),g.phys_set.tolist()))
B=pd.DataFrame(rows,columns=['labelled donor block','spearman(label dose, dose score)','strictly monotone','physical sets of its 5 arrays'])
print(B.to_string()); print('labelled blocks strictly monotone:',B['strictly monotone'].sum(),'of 10')
# same for proposed sets
rows=[]
for s,g in D.groupby('proposed_donor'):
    gg=g.copy(); gg['pd']=pd.to_numeric(gg.proposed_dose_gy.replace('5 or 8',6.5)); gg=gg.sort_values('pd'); rho=spearmanr(gg.pd,gg.dose_score).statistic
    rows.append((s,round(rho,2),bool((np.diff(gg.dose_score.values)>0).all())))
P=pd.DataFrame(rows,columns=['proposed set','spearman(proposed dose, score)','strictly monotone']); print(P.to_string())
# labelled unirradiated arrays
c=D[D.dose_label==0][['phys_set','dose_score','FDXR','DDB2','CDKN1A','proposed_dose_gy','dose_conf']]; print('\narrays LABELLED 0 Gy:\n',c.to_string())
ctrl=D[D.proposed_dose_gy.astype(str)=='0.0'][['phys_set','dose_label','dose_score','FDXR','DDB2','CDKN1A']]; print('\narrays PROPOSED 0 Gy:\n',ctrl.to_string())
print('\nmean (min-max) FDXR log2 of proposed 0 Gy arrays:',round(ctrl.FDXR.mean(),2),(ctrl.FDXR.min(),ctrl.FDXR.max()),' ; labelled 0 Gy arrays:',round(c.FDXR.mean(),2),(c.FDXR.min(),c.FDXR.max()))
irr=D[D.proposed_dose_gy.astype(str)!='0.0']; print('FDXR log2 of proposed irradiated arrays: min',irr.FDXR.min(),'max',irr.FDXR.max())
D[['dose_label','proposed_dose_gy','dose_conf','FDXR','DDB2','CDKN1A','GADD45A','BBC3','dose_score']].to_csv(OUT+'23_per_array_dose_gene_evidence.csv')
