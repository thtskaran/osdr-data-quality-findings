# Core analysis of the 50 raw arrays of GSE8917 (= OSD-152): per-array sex evidence, dose score, physical batch, versus labels on record.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
P='external/verification/v1_blood_labels/parsed/raw8917'
d=np.load(P+'_signal.npz'); sig=d['signal'].astype(float); gsm=list(d['gsm'])
pr=pd.read_csv(P+'_probes.tsv',sep='\t'); ar=pd.read_csv(P+'_arrays.tsv',sep='\t')
print('arrays',len(gsm),'features',sig.shape)
m=(pr.ControlType==0).values
pn=pr.ProbeName.values
# probes may repeat (replicated features) : collapse by mean
X=pd.DataFrame(np.log2(np.maximum(sig[m],16.0)),index=pn[m],columns=gsm)
X=X.groupby(level=0).mean()
Q=pd.DataFrame(quantile_norm(X.values),index=X.index,columns=X.columns)
ann=pr[m].drop_duplicates('ProbeName').set_index('ProbeName')
sym=ann.GeneName.reindex(Q.index)
# verify annotation of markers from the raw file itself
chk=ann.loc[Y_LIST+[XIST_PROBE],['GeneName','SystematicName','Description']]
print(chk.to_string())
# sex evidence
Ysc=Q.loc[Y_LIST].mean(0); xist=Q.loc[XIST_PROBE]; rps=Q.loc['A_23_P259314']
lab=pd.read_csv('research_notes/NASA record verification/v1_blood_labels/checks/geo_sample_records_GSE8917.csv')
lab['sex_label']=lab.chars.str.extract(r'Gender: (\w+)')[0]; lab['age_label']=lab.chars.str.extract(r'Age: (\d+)')[0]
lab['dose_label']=lab.title.str.extract(r'_([\d.]+)Gy_')[0].astype(float); lab['time_label']=lab.title.str.extract(r'_(\d+)hr_')[0].astype(int); lab['rep']=lab.title.str.extract(r'rep(\d)')[0].astype(int)
lab=lab.set_index('gsm').loc[gsm]
ds,n=dose_score(Q,sym)
print('dose-score probes',n)
T=pd.DataFrame({'sex_label':lab.sex_label,'age_label':lab.age_label,'rep':lab.rep,'time_label':lab.time_label,'dose_label':lab.dose_label,
  'RPS4Y1_log2':rps.round(2),'XIST_log2':xist.round(2),'Yscore_log2':Ysc.round(2),'dose_score':ds.round(3)})
T['sex_by_genes']=np.where((Ysc-Ysc.median()>0)&(xist<xist.median()),'male',np.where((Ysc-Ysc.median()<0)&(xist>xist.median()),'female','AMBIG'))
ar=ar.set_index('gsm'); T['barcode']=ar.barcode; T['scan_date']=ar.scan_date
T['sex_contradiction']=(T.sex_label!=T.sex_by_genes)
pd.set_option('display.width',250)
print(T.to_string())
print('Y-score gap: min male',Ysc[T.sex_by_genes=='male'].min().round(2),'max female',Ysc[T.sex_by_genes=='female'].max().round(2))
print('XIST gap: min female',xist[T.sex_by_genes=='female'].min().round(2),'max male',xist[T.sex_by_genes=='male'].max().round(2))
print('ambiguous:',(T.sex_by_genes=='AMBIG').sum(),'contradictions:',T.sex_contradiction.sum(),'of',len(T))
T.to_csv('research_notes/NASA record verification/v1_blood_labels/checks/09_raw152_per_array.csv')
Q.to_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym.to_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
