# OSD-157 48 h arrays (GSE44201, 25 arrays, G4112F). Raw FE files named by the laboratory as <GSM>_<donor letter>_<dose>Gy.
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
P='external/verification/v1_blood_labels/parsed/raw44201_48h'
d=np.load(P+'_signal.npz'); sig=d['signal'].astype(float); gsm=[x.split('_')[0] for x in d['gsm']]
pr=pd.read_csv(P+'_probes.tsv',sep='\t'); ar=pd.read_csv(P+'_arrays.tsv',sep='\t'); ar['gsm']=ar.gsm.str.split('_').str[0]; ar=ar.set_index('gsm')
m=(pr.ControlType==0).values; pn=pr.ProbeName.values
X=pd.DataFrame(np.log2(np.maximum(sig[m],16.0)),index=pn[m],columns=gsm).groupby(level=0).mean()
Q=pd.DataFrame(quantile_norm(X.values),index=X.index,columns=X.columns)
ann=pr[m].drop_duplicates('ProbeName').set_index('ProbeName'); sym=ann.GeneName.reindex(Q.index)
print(ann.loc[[p for p in Y_LIST+[XIST_PROBE] if p in ann.index],['GeneName','Description']].to_string())
rec=pd.read_csv(OUT+'geo_GSE44201_sample_records.tsv',sep='\t',quoting=3).set_index('gsm')
fn={}
for f in os.listdir('external/verification/v1_blood_labels/geo/raw44201_48h'):
    g=f.split('_')[0]; mm=re.match(r'GSM\d+_(\w+?)_([\d.]+)Gy',f); fn[g]=(mm.group(1),float(mm.group(2)))
T=pd.DataFrame({'file_donor':{g:fn[g][0] for g in gsm},'file_dose':{g:fn[g][1] for g in gsm}})
T['rep_title']=rec.title.reindex(T.index).str.extract(r'rep(\d)')[0]; T['sex_label']=rec.gender.reindex(T.index); T['age_label']=rec.age.reindex(T.index); T['dose_label']=rec.treatment.reindex(T.index).str.replace('Gy','').astype(float)
Ysc=Q.loc[Y_LIST].mean(axis=0); xist=Q.loc[XIST_PROBE]
T['RPS4Y1']=Q.loc['A_23_P259314'].round(2); T['XIST']=xist.round(2); T['Yscore']=Ysc.round(2)
T['sex_by_genes'],_g=sex_call(Ysc.values,xist.values); print('sex-call gaps (Y score, XIST):',round(_g[1],2),round(_g[3],2))
ds,n=dose_score(Q,sym); T['dose_score']=ds.round(3); print('dose probes',n)
T['barcode']=ar.barcode; T['scan_date']=ar.scan_date
T['sex_contradiction']=T.sex_label!=T.sex_by_genes
pd.set_option('display.width',250)
print(T.sort_values(['file_donor','file_dose']).to_string())
print('48h: sex contradictions',T.sex_contradiction.sum(),'of',len(T))
print('file-name donor letter vs sex genes:\n',pd.crosstab(T.file_donor,T.sex_by_genes))
print('file-name dose == deposit dose label for all?',(T.file_dose==T.dose_label).all())
# per donor monotonicity of dose score (file-name doses)
rows=[]
for dn,g in T.groupby('file_donor'):
    g=g.sort_values('file_dose'); rho=pd.Series(g.dose_score.values).corr(pd.Series(g.file_dose.values),method='spearman')
    rows.append((dn,round(rho,2),list(g.dose_score.round(2))))
print(pd.DataFrame(rows,columns=['donor','spearman_dose_vs_score','scores_in_dose_order']).to_string())
T.to_csv(OUT+'13_osd157_48h_per_array.csv')
