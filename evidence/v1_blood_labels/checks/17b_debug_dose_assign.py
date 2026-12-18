import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','SMCY','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
A=pd.read_csv(OUT+'17_final_reconstruction_152.csv',index_col=0); Q=Q[A.index]
ds,_=dose_score(Q,sym); ds=ds.values
M=Q.values[~sym.isin(bad_sym).values]; dv=np.array([0,0.5,2,5,8.0])
grp=A.expr_donor.values
a1,p1=assign_doses2(M,grp,dv,init_score=ds)
a0,p0=assign_doses(M,grp,dv,init_score=ds)
b,llr=loso_dose(M,grp,a1,dv)
b0,llr0=loso_dose(M,grp,a0,dv)
D=pd.DataFrame({'grp':grp,'ds':ds.round(2),'assign_doses2':dv[a1],'assign_doses':dv[a0],'loso_from_a1':dv[b],'llr':llr.round(1),'loso_from_a0':dv[b0]},index=A.index)
print(D.sort_values(['grp']).to_string())
