import pandas as pd, numpy as np, re
from scipy import stats
OUT='how-it-was-tested/reprocessing-predictions/checks/'
V=pd.read_csv('data/OSD-720/GLDS-699_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
st=pd.read_csv('data/OSD-720/GLDS-699_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
cond=st.condition; sex=cond.str.split(r'\.\.\.').str[0]
swapped=['GSM8394930','GSM8394931','GSM8394937','GSM8394971','GSM8394989','GSM8394990','GSM8394998','GSM8394999']
print(V.shape, 'samples in table:',len(V.columns), 'swapped present:',[s for s in swapped if s in V.columns])
Vx=V[V.mean(axis=1)>=6]; print('genes',len(Vx))
# centre within sex
X=Vx.copy()
for sx in ('Male','Female'):
    cs=[c for c in X.columns if sex[c]==sx]; X[cs]=X[cs].sub(X[cs].mean(axis=1),axis=0)
u,s,vt=np.linalg.svd(X.values.T,full_matrices=False); PC=pd.DataFrame(u[:,:5]*s[:5],index=X.columns)
print('variance explained PC1-5:',np.round(s[:5]**2/np.sum(s**2),3))
und=[c for c in X.columns if c not in swapped]
def resid(c,pool):
    grp=cond[c]; mates=[m for m in pool if cond[m]==grp and m!=c]
    return float(np.sqrt(((PC.loc[c]-PC.loc[mates].mean())**2).sum())) if len(mates)>=2 else np.nan
dist={c:resid(c,und) for c in X.columns}
D=pd.Series(dist).dropna().sort_values(ascending=False)
print('top 10 residual distances to own labelled group centroid (undisputed pool as centroid):'); print(D.head(10).round(2).to_string())
for c in ('GSM8394937','GSM8394971'): print(c,'rank',list(D.index).index(c)+1,'of',len(D),'dist %.2f ; median of undisputed %.2f'%(D[c],D[[x for x in D.index if x in und]].median()))
for c in ['GSM8394930','GSM8394931','GSM8394989','GSM8394990','GSM8394998','GSM8394999']: print(c,'rank',list(D.index).index(c)+1 if c in D.index else None)
# P9: radiation signature males 440 d: sham vs cs137 (undisputed)
m=[c for c in und if cond[c].startswith('Male') and cond[c].endswith('440.day')]
sh=[c for c in m if 'sham' in cond[c]]; cs=[c for c in m if 'cesium' in cond[c]]; print('males 440d undisputed: sham',len(sh),'cs137',len(cs))
def sigg(a,b):
    t=stats.ttest_ind(Vx[a],Vx[b],axis=1,equal_var=False).statistic; t=pd.Series(np.nan_to_num(t),index=Vx.index); g=t.abs().sort_values(ascending=False).head(300).index
    return g,Vx.loc[g,a].mean(axis=1),Vx.loc[g,b].mean(axis=1)
def sc(s,g,ma,mb): w=ma-mb; return float(((Vx.loc[g,s]-(ma+mb)/2)*w).sum()/np.sqrt((w**2).sum()))
err=0; allp=[]
for s in sh+cs:
    a=[x for x in sh if x!=s]; b=[x for x in cs if x!=s]; g,ma,mb=sigg(a,b); p=sc(s,g,ma,mb); err+= (p>0)!=(s in sh)
print('radiation LOO error: %d/%d'%(err,len(sh+cs)))
# permutation null of LOO error over relabelings of those samples
import itertools,random
random.seed(1); pool=sh+cs; ns=len(sh); errs=[]
for _ in range(100):
    A=random.sample(pool,ns); B=[x for x in pool if x not in A]; e=0
    for s in pool:
        a=[x for x in A if x!=s]; b=[x for x in B if x!=s]; g,ma,mb=sigg(a,b); p=sc(s,g,ma,mb); e+= (p>0)!=(s in A)
    errs.append(e)
print('permuted-label LOO error: mean %.2f, min %d; P(err<=observed)=%.2f'%(np.mean(errs),min(errs),np.mean(np.array(errs)<=err)))
g,ma,mb=sigg(sh,cs)
for c in ('GSM8394937',):
    print(c,'(NASA label cesium-137 100 cGy; claim: sham animal) score %.2f (positive = sham side); sham-side scores of undisputed sham: %s ; Cs side: %s'%(sc(c,g,ma,mb),np.round([sc(x,g,ma,mb) for x in sh],2),np.round([sc(x,g,ma,mb) for x in cs],2)))
