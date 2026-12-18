import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
from sklearn.metrics import adjusted_rand_score
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
T=pd.read_csv(OUT+'09_raw152_per_array.csv',index_col=0); Q=Q[T.index]
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','SMCY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
keep=~sym.isin(bad_sym).values
M=Q.values[keep]; ds=T.dose_score.values
# ---- (a) donor groups from expression only, per sex
grp=np.full(len(T),-1); gid=0; info=[]
for sx in ['female','male']:
    ix=np.where(T.sex_by_genes.values==sx)[0]
    R=residualise_on(M[:,ix],ds[ix]); top=np.argsort(R.var(1))[-3000:]
    C=np.corrcoef(R[top].T)
    g,s,frac=balanced_partition(C,5,5,restarts=300,seed=1)
    print(sx,'best objective',round(s,3),'fraction of restarts reaching it',round(frac,3))
    grp[ix]=g+gid; gid+=5
T['expr_donor']=grp
# physical sets from scan date / barcode (metadata only, hand-derived; see claim sheet)
def physical(row):
    d=row.scan_date[:10]; b=int(row.barcode)
    if 251239149561<=b<=251239149571: return 'P1'
    if 251239149588<=b<=251239149592: return 'P2'
    if 251239149888<=b<=251239149892: return 'P3'
    if 251239149938<=b<=251239149942: return 'P4'
    if b in (251239151739,251239151740,251239151741,251239151742,251239151743): return 'P5'   # 04-04-2007, F
    if b in (251239151779,251239151780,251239151781,251239151782,251239151892): return 'P6'   # 04-20/22-2007, F
    if b in (251239151805,251239151806,251239151807,251239151808,251239151853): return 'P7'   # 04-12-2007, F
    if b in (251239151810,251239151811,251239151812,251239151813,251239151814): return 'P8'   # 04-05-2007, M
    if b in (251239151048,251239151049,251239151974,251239151975,251239151976): return 'P9'   # 02-28/03-01-2007, M
    if 251239152024<=b<=251239152028: return 'P10'                                          # 04-11-2007, M
T['phys_set']=T.apply(physical,axis=1)
print('ARI expression-only donors vs scan/barcode sets:',round(adjusted_rand_score(T.expr_donor,T.phys_set),4))
print(pd.crosstab(T.expr_donor,T.phys_set))
# sex homogeneity of physical sets
print('sets sex-homogeneous:',all(T.groupby('phys_set').sex_by_genes.nunique()==1))
# ---- (b) time of each set
sets=sorted(T.expr_donor.unique())
setlab=T.groupby('expr_donor').time_label.agg(lambda x:x.value_counts().to_dict())
print('labelled time composition per expression donor:\n',setlab.to_string())
# training sets: those whose arrays all carry one time label
pure=[s for s in sets if T[T.expr_donor==s].time_label.nunique()==1]
print('sets with a single labelled time:',pure)
def tscore(train_idx,test_idx,y,ntop=300):
    A=M[:,train_idx]; yy=y[train_idx]
    mu1=A[:,yy==1].mean(1); mu0=A[:,yy==0].mean(1)
    v=(A[:,yy==1].var(1)+A[:,yy==0].var(1))/2+1e-3
    t=np.abs(mu1-mu0)/np.sqrt(v); top=np.argsort(t)[-ntop:]
    w=(mu1-mu0)[top]/v[top]; b=((mu1+mu0)/2)[top]
    return ((M[top][:,test_idx]-b[:,None])*w[:,None]).sum(0)
y=(T.time_label.values==24).astype(int)
tr=np.where(T.expr_donor.isin(pure))[0]
cv=pd.Series(np.nan,index=T.index)
for s in pure:
    te=np.where(T.expr_donor==s)[0]; trn=np.array([i for i in tr if T.expr_donor.values[i]!=s])
    cv.iloc[te]=tscore(trn,te,y)
acc=((cv>0).astype(int).values[tr]==y[tr]).mean()
print('leave-one-set-out time classification of labelled-consistent sets: array accuracy',round(acc,3),'n',len(tr))
unk=[s for s in sets if s not in pure]
tsc=pd.Series(np.nan,index=T.index); tsc.iloc[tr]=cv.iloc[tr]
for s in unk:
    te=np.where(T.expr_donor==s)[0]; tsc.iloc[te]=tscore(tr,te,y)
T['time_score']=tsc.round(2)   # >0 => 24 h
T['time_by_expr']=np.where(tsc>0,24,6)
print(T.groupby('expr_donor').agg(n=('time_score','size'),mean_time_score=('time_score','mean'),n24=('time_by_expr',lambda x:(x==24).sum()),labelled=('time_label',lambda x:x.value_counts().to_dict())).round(2).to_string())
T['time_set']=T.groupby('expr_donor').time_by_expr.transform(lambda x:24 if (x==24).sum()>=3 else 6)
# ---- (c) doses within each donor group
Cen=M
sg=T.expr_donor.values
assign,post=assign_doses(Cen,sg,[0,0.5,2,5,8],init_score=ds)
dv=np.array([0,0.5,2,5,8])
T['dose_inferred']=dv[assign]; T['dose_post_max']=post.max(1).round(3)
for k,d in enumerate(dv): T[f'p_{d}']=post[:,k].round(3)
T['dose_label_ok']=(T.dose_inferred==T.dose_label)
print(T[['expr_donor','sex_by_genes','time_label','time_set','dose_label','dose_inferred','dose_post_max','dose_score']].to_string())
print('dose label equals inferred dose: ',T.dose_label_ok.sum(),'of 50')
T.to_csv(OUT+'11_reconstruct_152.csv')
