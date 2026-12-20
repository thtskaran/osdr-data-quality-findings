# Sex-marker check. Pre-stated before running:
# Markers: Y-linked Ddx3y, Eif2s3y, Kdm5d, Uty (mouse); X-inactivation Xist.
# Per sample: Y = sum of normalised counts of the four Y genes; X = normalised count of Xist; both scaled to per million of total normalised counts.
# Score = log2((Y+1)/(X+1)). Rule: score > 0 male, score < 0 female (no tuning).
# Validation (known sex): OSD-242 (24 male liver), OSD-525 (male cerebellum, per catalogue), OSD-245 (59 female liver), OSD-511 (female mammary).
# Error rate = misclassified / total in these controls. Then apply to OSD-759 (recorded all male) and report each sample and its group.
import sys,glob
import numpy as np, pandas as pd
Y=['Ddx3y','Eif2s3y','Kdm5d','Uty']; X='Xist'
def load(n):
    d=f'data/OSD-{n}/'
    nc=glob.glob(d+'*_Normalized_Counts_GLbulkRNAseq.csv')[0]
    de=glob.glob(d+'*_differential_expression_GLbulkRNAseq.csv')[0]
    sym=pd.read_csv(de,usecols=[0,1],index_col=0).iloc[:,0]
    M=pd.read_csv(nc,index_col=0)
    M.index=[sym.get(i,i) for i in M.index]
    M=M[~M.index.duplicated(keep='first')]
    return M
def score(M):
    tot=M.sum(0)/1e6
    y=M.loc[[g for g in Y if g in M.index]].sum(0)/tot
    x=M.loc[X]/tot
    return pd.DataFrame({'Y_cpm':y,'Xist_cpm':x,'score':np.log2((y+1)/(x+1))})
res={}
for n,truth in [(242,'male'),(525,'male'),(245,'female'),(511,'female'),(759,'recorded male')]:
    S=score(load(n)); S['study']=n; S['truth']=truth; S['call']=np.where(S.score>0,'male','female')
    res[n]=S
    S.round(2).to_csv(f'blind-check/answers/non-plant-3/checks/sex_OSD{n}.csv')
    print(n,truth,'n=',len(S),'calls:',S.call.value_counts().to_dict(),'score range',round(S.score.min(),2),round(S.score.max(),2))
ctrl=pd.concat([res[n] for n in (242,525,245,511)])
err=(ctrl.call!=ctrl.truth).sum(); print('CONTROL error',err,'of',len(ctrl))
S=res[759]; print(S.round(2).to_string())
