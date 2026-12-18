# Final label-free reconstruction of OSD-152 (raw GSE8917) with honest dose confidences calibrated on OSD-155.
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from sklearn.metrics import adjusted_rand_score
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','SMCY','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
# ======== calibration on OSD-155
T=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
samp=[c for c in T.columns if c.endswith('extract 1')]
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=rows[0]
g=lambda r,k:r[h.index(k)]
meta=pd.DataFrame([{'sample':r[1],'donor':g(r,'Characteristics[Donor]'),'sex':g(r,'Characteristics[Sex]').lower(),'dose':float(g(r,'Factor Value[Absorbed Radiation Dose]'))} for r in rows[1:]]).set_index('sample').loc[samp]
X=T.set_index('ProbeName'); symb=X.SYMBOL; X=X[samp].astype(float); dup=X.index.duplicated(); X=X[~dup]; symb=symb[~dup]; X=X.dropna(); symb=symb.reindex(X.index)
M155=X.values[~symb.isin(bad_sym).values]; dv=np.array([0.0,0.1,0.5,2.0])
ds155,_=dose_score(X,symb); ds155=ds155.values
dc=np.searchsorted(dv,meta.dose.values)  # dose index
gtrue=meta.donor.factorize()[0]
rec_assign,_=assign_doses2(M155,gtrue,dv,init_score=ds155)
best,llr=loso_dose(M155,gtrue,rec_assign,dv)
ok=(best==dc)
cal=pd.DataFrame({'llr':llr,'ok':ok,'dose':meta.dose.values})
bins=[0,1,2,4,8,16,1e9]
cal['bin']=pd.cut(cal.llr,bins,right=False)
print('OSD-155 calibration (true donor groups, leave-group-out dose profiles): overall accuracy',round(ok.mean(),3))
print(cal.groupby('bin',observed=True).ok.agg(['size','mean']).round(3).to_string())
print(cal.groupby('dose').ok.mean().round(3).to_dict())
# ======== OSD-152
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
A=pd.read_csv(OUT+'09_raw152_per_array.csv',index_col=0); Q=Q[A.index]
Ysc=Q.loc[Y_LIST].mean(axis=0).values; xist=Q.loc[XIST_PROBE].values
call,(ty,gy,tx,gx)=sex_call(Ysc,xist); A['sex_by_genes']=call
print('OSD-152 sex-call gaps: Y-score gap',round(gy,2),'XIST gap',round(gx,2),'; ambiguous',(call=='AMBIG').sum())
ds,_=dose_score(Q,sym); ds=ds.values
M=Q.values[~sym.isin(bad_sym).values]; dv5=np.array([0,0.5,2,5,8.0])
grp,di,post=reconstruct(M,ds,call,lambda n:[5]*(n//5),dv5,restarts=100,rounds=3)
best,llr=loso_dose(M,grp,di,dv5)
A['expr_donor']=grp; A['dose_inferred']=dv5[best]; A['dose_llr']=llr.round(2)
print('assignment by full-fit vs leave-group-out agree:',(best==di).sum(),'of 50')
A.to_csv(OUT+'17_final_reconstruction_152.csv')
print(A[['sex_label','sex_by_genes','time_label','dose_label','expr_donor','dose_inferred','dose_llr']].to_string())
