# OSD-367: do the expression data support NASA's / the titles' irradiated-vs-sham labels (0 Gy vs 0.5 Gy alpha), as opposed to the
# archive description text (0, 0.1, 2.5 Gy proton; 4 h or 16 h)?  Test stated before run: DNA-damage-response panel
# (CDKN1A, GADD45A, MDM2, BTG2, PLK2, DDB2, FDXR, SESN1, TP53I3, BAX) mean log2 expression; a Mann-Whitney test irradiated vs sham,
# and leave-one-out nearest-mean classification. If labels are right we expect separation (AUC near 1); if sample labels were
# scrambled we expect AUC near 0.5.
import pandas as pd,numpy as np,re
from scipy import stats
D='data/OSD-367/'
st=pd.read_csv(D+'GLDS-367_array_SampleTable_GLmicroarray.csv').set_index('sample')['group']
h=pd.read_csv(D+'GLDS-367_array_normalized_expression_GLmicroarray.csv',nrows=0).columns
S=[c for c in h if c.startswith('GSM')]
df=pd.read_csv(D+'GLDS-367_array_normalized_expression_GLmicroarray.csv',usecols=['SYMBOL']+S,low_memory=False)
df=df[df.SYMBOL.notna()].groupby('SYMBOL').mean()
panel=[g for g in ['CDKN1A','GADD45A','MDM2','BTG2','PLK2','DDB2','FDXR','SESN1','TP53I3','BAX'] if g in df.index]
print('panel',panel)
irr={s:('He-4' in st[s]) for s in S}
z=(df.loc[panel]-df.loc[panel].mean(axis=1).values[:,None])/df.loc[panel].std(axis=1).values[:,None]
sc=z.mean()
a=[sc[s] for s in S if irr[s]]; b=[sc[s] for s in S if not irr[s]]
u=stats.mannwhitneyu(a,b); auc=u.statistic/(len(a)*len(b))
print('n irradiated',len(a),'n sham',len(b),'AUC',round(auc,3),'p',round(u.pvalue,4))
ok=0
for s in S:
    oa=[sc[x] for x in S if x!=s and irr[x]]; ob=[sc[x] for x in S if x!=s and not irr[x]]
    call=abs(sc[s]-np.mean(oa))<abs(sc[s]-np.mean(ob)); ok+= (call==irr[s])
print('leave-one-out accuracy',ok,'of',len(S))
# time: descriptions say first 9 GSM (589450-589458) are 4 h and last 7 are 16 h; titles/NASA give study title 16 h. 
# Test: if two time groups existed, the top PCs would separate GSM589450-58 from 589459-65 irrespective of dose.
X=df.loc[df.var(axis=1).sort_values(ascending=False).index[:2000]]
X=X.sub(X.mean(axis=1),axis=0)
u_,s_,vt=np.linalg.svd(X.values,full_matrices=False)
grp=np.array([int(x[3:])<=589458 for x in S])
for k in range(3):
    t=stats.mannwhitneyu(vt[k][grp],vt[k][~grp]); print('PC',k+1,'variance share',round(s_[k]**2/np.sum(s_**2),3),'AUC for "first 9 vs last 7 arrays"',round(t.statistic/(grp.sum()*(~grp).sum()),3))
