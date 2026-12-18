# Robust rank-based dose reconstruction: validate on OSD-155 (true donor groups and reconstructed groups), then apply to OSD-152.
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','SMCY','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
T=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
samp=[c for c in T.columns if c.endswith('extract 1')]
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=rows[0]
g=lambda r,k:r[h.index(k)]
meta=pd.DataFrame([{'sample':r[1],'donor':g(r,'Characteristics[Donor]'),'dose':float(g(r,'Factor Value[Absorbed Radiation Dose]'))} for r in rows[1:]]).set_index('sample').loc[samp]
X=T.set_index('ProbeName'); symb=X.SYMBOL; X=X[samp].astype(float); dup=X.index.duplicated(); X=X[~dup]; symb=symb[~dup]; X=X.dropna(); symb=symb.reindex(X.index)
M155=X.values[~symb.isin(bad_sym).values]; dv=np.array([0.0,0.1,0.5,2.0]); ds155,_=dose_score(X,symb); ds155=ds155.values
dc=np.searchsorted(dv,meta.dose.values); gtrue=meta.donor.factorize()[0]
rk,sup,idx=rank_dose(M155,gtrue,ds155,4,B=2)
ok=(rk==dc); print('OSD-155 rank-based dose (true donor groups): accuracy',round(ok.mean(),3))
Pc,sg=rank_confidence(idx,gtrue,rk,4); print('index sigma',round(sg,3)); sup=Pc
cal=pd.DataFrame({'sup':sup,'ok':ok}); cal['bin']=pd.cut(cal.sup,[0,0.5,0.7,0.8,0.9,0.95,0.99,1.0001],right=False)
print(cal.groupby('bin',observed=True).ok.agg(['size','mean']).round(3).to_string())
# what does the full set of dose-score-only ordering give (a-priori genes only)?
rk0=np.zeros(len(meta),int)
for s in set(gtrue):
    ix=np.where(gtrue==s)[0]; r=rankdata(ds155[ix]).astype(int)-1; rk0[ix]=np.round(r*(3)/max(len(ix)-1,1)).astype(int) if len(ix)<4 else r
print('a-priori 23-gene score only (true donor groups): accuracy',round((rk0==dc).mean(),3))
# OSD-152
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
A=pd.read_csv(OUT+'17_final_reconstruction_152.csv',index_col=0); Q=Q[A.index]
ds,_=dose_score(Q,sym); ds=ds.values; M=Q.values[~sym.isin(bad_sym).values]; dv5=np.array([0,0.5,2,5,8.0])
rk,sup,idx=rank_dose(M,A.expr_donor.values,ds,5,B=2)
Pc2,sg2=rank_confidence(idx,A.expr_donor.values,rk,5); print('OSD-152 index sigma',round(sg2,3)); A['dose_rank']=dv5[rk]; A['dose_rank_support']=Pc2.round(3)
a1,_=assign_doses2(M,A.expr_donor.values,dv5,init_score=ds); A['dose_profile']=dv5[a1]
A['agree']=A.dose_rank==A.dose_profile
print('OSD-152: rank-based vs profile-based agree on',A.agree.sum(),'of 50 arrays; deposit label equals rank-based on',(A.dose_label==A.dose_rank).sum())
print(A[['expr_donor','dose_label','dose_rank','dose_rank_support','dose_profile','agree']].sort_values('expr_donor').to_string())
A.to_csv(OUT+'18_rank_dose_152.csv')
