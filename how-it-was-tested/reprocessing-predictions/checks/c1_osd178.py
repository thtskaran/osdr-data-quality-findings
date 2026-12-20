import pandas as pd, numpy as np, itertools
from scipy import stats
N=pd.read_csv('data/OSD-178/GLDS-178_array_normalized_expression_GLmicroarray.csv',low_memory=False)
st=pd.read_csv('data/OSD-178/GLDS-178_array_SampleTable_GLmicroarray.csv')
cols=[c for c in N.columns if c.startswith('GSM')]
print(len(cols),'arrays;',st.group.value_counts().head(30).to_string())
genes="CDKN1A MDM2 GADD45A BAX BBC3 PPM1D TP53INP1 SESN1 DDB2 XPC FDXR ZMAT3 TNFRSF10B RRM2B PHLDA3".split()
d=N[N.SYMBOL.isin(genes)].copy(); print('genes found',sorted(d.SYMBOL.unique()),'probes',len(d))
X=d[cols].astype(float); X['S']=d.SYMBOL.values; X=X.groupby('S').mean()
Z=(X.sub(X.mean(axis=1),axis=0)).div(X.std(axis=1),axis=0); score=Z.mean(axis=0)
g=dict(zip(st['sample'],st['group']))
def lab(c):
    s=g[c]
    return 'direct' if 'directly' in s else ('bystander' if 'bystander' in s else 'sham')
def hr(c): 
    import re; return re.search(r'& ([\d.]+) hour',g[c]).group(1)
df=pd.DataFrame({'gsm':cols,'nasa_label':[lab(c) for c in cols],'hour':[hr(c) for c in cols],'score':score.values})
df['truth']=df.nasa_label
df.loc[df.gsm=='GSM526647','truth']='bystander'   # GEO's label for the disputed array
print(df[df.hour=='4'].sort_values('score').to_string())
df.to_csv('how-it-was-tested/reprocessing-predictions/checks/c1_osd178_scores.csv',index=False)
# all-times LOO: direct vs not direct, undisputed arrays (all time points), score threshold midpoint
und=df[df.gsm!='GSM526647'].copy(); und['y']=(und.nasa_label=='direct').astype(int)
err=0; res=[]
for i,r in und.iterrows():
    tr=und.drop(i); m1=tr[tr.y==1].score.mean(); m0=tr[tr.y==0].score.mean(); thr=(m1+m0)/2
    pred=int(r.score>thr); res.append((r.gsm,r.hour,r.y,pred)); err+= pred!=r.y
print('LOO error direct vs not-direct, all 71 undisputed arrays (all time points): %d/%d'%(err,len(und)))
r4=pd.DataFrame(res,columns=['gsm','hour','y','pred']); r4=r4[r4.hour=='4']; print('4 h only LOO errors %d/%d'%((r4.y!=r4.pred).sum(),len(r4)))
# distribution of score by class at all time points
for h in sorted(df.hour.unique(),key=float):
    s=df[(df.hour==h)&(df.gsm!='GSM526647')].groupby('nasa_label').score.mean().round(2).to_dict(); print('hour',h,s)
# place the disputed one with the 4 h threshold fixed on all other 4-h arrays (direct n=4 vs non-direct n=7)
t4=df[(df.hour=='4')&(df.gsm!='GSM526647')]; m1=t4[t4.nasa_label=='direct'].score.mean(); m0=t4[t4.nasa_label!='direct'].score.mean(); thr=(m1+m0)/2
x=float(df[df.gsm=='GSM526647'].score.iloc[0]); print('4h: direct mean %.3f non-direct mean %.3f midpoint %.3f; GSM526647 score %.3f -> %s'%(m1,m0,thr,x,'direct' if x>thr else 'not direct'))
# exact permutation: how many of the 11 4h undisputed arrays' labelings... rank of the disputed score within direct and non-direct
print('disputed score exceeds %d of 4 direct and %d of 7 non-direct at 4 h'%((t4[t4.nasa_label=='direct'].score<x).sum(),(t4[t4.nasa_label!='direct'].score<x).sum()))
# permutation null: random assignment of the 4 direct labels among the 11 undisputed 4 h arrays; statistic = AUC
from itertools import combinations
sc=t4.score.values; true=(t4.nasa_label=='direct').values
def auc(lbl): a=sc[lbl]; b=sc[~lbl]; return np.mean([(u>v)+0.5*(u==v) for u in a for v in b])
a0=auc(true); allc=[auc(np.isin(np.arange(len(sc)),c)) for c in combinations(range(len(sc)),4)]
print('4 h AUC direct vs non-direct on undisputed: %.3f; exact permutation p = %.4f (of %d labelings)'%(a0,np.mean(np.array(allc)>=a0-1e-12),len(allc)))
