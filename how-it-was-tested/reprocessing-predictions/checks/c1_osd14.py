import pandas as pd, numpy as np
from scipy import stats
N=pd.read_csv('data/OSD-14/GLDS-14_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
cols=[c for c in N.columns if c.startswith('Paer')]
N['locus']=N.ProbesetID.str.extract(r'^(PA\d+)')[0]
alg=['PA0762']+['PA%d'%i for i in range(3540,3552)]
S=N[N.locus.isin(alg)].drop_duplicates('locus'); print('alg set found:',S.locus.tolist(),len(S))
H=[c for c in cols if 'RWV-H' in c]; V=[c for c in cols if 'RWV-V' in c]; R=[c for c in cols if 'RPoM' in c]
X=N[cols].astype(float)
dVH=X[V].mean(axis=1)-X[H].mean(axis=1)
sv=dVH[S.index]; print('V minus H, alg set: mean %.3f; up in %d/%d genes'%(sv.mean(),(sv>0).sum(),len(sv))); print(dict(zip(S.locus,sv.round(2))))
# null: random sets of 13 probe sets
rng=np.random.default_rng(0); allv=dVH.values; allv=allv[np.isfinite(allv)]
nul=np.array([rng.choice(allv,len(S),replace=False).mean() for _ in range(5000)])
print('one-sided P(random 13-set mean >= observed V-H) = %.4f ; P(<= observed) = %.4f; null sd %.3f'%((nul>=sv.mean()).mean(),(nul<=sv.mean()).mean(),nul.std()))
# per-gene t-tests
t=stats.ttest_ind(X.loc[S.index,V],X.loc[S.index,H],axis=1,equal_var=False); print('per-gene Welch p V v H:',dict(zip(S.locus,np.round(t.pvalue,3))))
# P7b: genome-wide similarity to RPM
Xc=X.sub(X.mean(axis=1),axis=0)
mH=Xc[H].mean(axis=1); mV=Xc[V].mean(axis=1); mR=Xc[R].mean(axis=1)
ok=np.isfinite(mH)&np.isfinite(mV)&np.isfinite(mR)
print('genome-wide centred profile correlation: r(H,RPM)=%.3f r(V,RPM)=%.3f r(H,V)=%.3f'%(stats.pearsonr(mH[ok],mR[ok])[0],stats.pearsonr(mV[ok],mR[ok])[0],stats.pearsonr(mH[ok],mV[ok])[0]))
# also array-level distances
d=lambda a,b: np.sqrt(np.nanmean((X[a]-X[b])**2))
print('mean root-square distance to RPM arrays: H %.3f  V %.3f'%(np.mean([d(h,r) for h in H for r in R]),np.mean([d(v,r) for v in V for r in R])))
nH=(mH[ok]-mR[ok]); nV=(mV[ok]-mR[ok]); print('number of probe sets |log2| >1 vs RPM: H %d, V %d'%((np.abs(nH)>1).sum(),(np.abs(nV)>1).sum()))
# OSD-15: V vs GC, FLT vs GC on alg set (supplementary)
M=pd.read_csv('data/OSD-15/GLDS-15_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
M['locus']=M.ProbesetID.str.extract(r'^(PA\d+)')[0]; c15=[c for c in M.columns if c.startswith('Paer')]
GC=[c for c in c15 if '_GC_' in c]; V15=[c for c in c15 if 'RWV-V' in c]; F=[c for c in c15 if 'FLT' in c]
S15=M[M.locus.isin(alg)].drop_duplicates('locus'); Y=M[c15].astype(float)
for nm,g in (('RWV-V - GC',V15),('FLT - GC',F)):
    dd=Y.loc[S15.index,g].mean(axis=1)-Y.loc[S15.index,GC].mean(axis=1); print('OSD-15',nm,'alg set mean %.3f up %d/%d'%(dd.mean(),(dd>0).sum(),len(dd)))
print('identical RWV-V arrays between OSD-14 and 15? max abs diff:',np.nanmax(np.abs(X.loc[:, V].values-0)) if False else '')
# are the RWV-V columns in the two studies the same numbers? (match by probeset id)
a=N.set_index('ProbesetID')[V].astype(float); b=M.set_index('ProbesetID')[V15].astype(float); j=a.index.intersection(b.index)
print('RWV-V arrays in 14 and 15: common probe sets',len(j),'max abs diff', float(np.nanmax(np.abs(a.loc[j].values-b.loc[j].values))))
