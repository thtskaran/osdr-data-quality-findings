import pandas as pd, numpy as np, itertools
from scipy import stats
d='data/OSD-936/'
C=pd.read_csv(d+'GLDS-764_rna_seq_Normalized_Counts_Ground_GLbulkRNAseq.csv',index_col=0)
print(C.shape,list(C.columns))
L=np.log2(C.astype(float)+1); L=L[C.mean(axis=1)>=10]; print('genes mean>=10:',len(L))
lam=['s-microg_24h_laminin','1g_laminin_1','1g_laminin_2']; non=['1g_1','s-microg_1h','s-microg_24h']; x='s-microg_1h_laminin'
dl=((L['s-microg_24h_laminin']-L['s-microg_24h'])+(L[['1g_laminin_1','1g_laminin_2']].mean(axis=1)-L['1g_1']))/2
dx=L[x]-L['s-microg_1h']
print('5a: r(1h_laminin - 1h, laminin effect) = %.3f ; rho = %.3f'%(stats.pearsonr(dx,dl)[0],stats.spearmanr(dx,dl)[0]))
# null: other differences between non-coated samples and between laminin samples vs same dl (dl built from other pairs, so use pairs not involved)
nul={}
for a,b in itertools.permutations(L.columns,2):
    if a==x or b==x or a in ('s-microg_24h_laminin','1g_laminin_1','1g_laminin_2','s-microg_24h','1g_1') and b in ('s-microg_24h_laminin','1g_laminin_1','1g_laminin_2','s-microg_24h','1g_1'): continue
    nul[(a,b)]=stats.pearsonr(L[a]-L[b],dl)[0]
print('pairs not using dl samples as both members: ',{k:round(v,3) for k,v in nul.items()})
# all other pairs among the 6 undisputed + x (ordered): null distribution of r with dl
allp={(a,b):stats.pearsonr(L[a]-L[b],dl)[0] for a,b in itertools.permutations(L.columns,2) if a!=b}
v=np.array(list(allp.values())); print('r(dx,dl) rank among all %d ordered pairs: %d'%(len(v),(v>stats.pearsonr(dx,dl)[0]).sum()+1))
# 5b LOO nearest centroid, 300 genes top |t|
und=lam+non; y={s:1 for s in lam}; y.update({s:0 for s in non})
def sig(train):
    a=[s for s in train if y[s]==1]; b=[s for s in train if y[s]==0]
    t=stats.ttest_ind(L[a],L[b],axis=1,equal_var=False).statistic; t=pd.Series(np.nan_to_num(t),index=L.index); g=t.abs().sort_values(ascending=False).head(300).index
    return g,L.loc[g,a].mean(axis=1),L.loc[g,b].mean(axis=1)
def classify(s,train):
    g,ma,mb=sig(train); v=L.loc[g,s]; da=np.sqrt(((v-ma)**2).sum()); db=np.sqrt(((v-mb)**2).sum()); return int(da<db),da,db
def loo(labels):
    ok=0
    for s in und:
        tr=[t for t in und if t!=s]
        a=[t for t in tr if labels[t]==1]; b=[t for t in tr if labels[t]==0]
        if len(a)<2 or len(b)<2: return None
        yy=dict(y); 
        global yglob
        ok+= 0
    return ok
def loo_acc(labels):
    ok=0
    for s in und:
        tr=[t for t in und if t!=s]; a=[t for t in tr if labels[t]==1]; b=[t for t in tr if labels[t]==0]
        t=stats.ttest_ind(L[a],L[b],axis=1,equal_var=False).statistic; t=pd.Series(np.nan_to_num(t),index=L.index); g=t.abs().sort_values(ascending=False).head(300).index
        ma=L.loc[g,a].mean(axis=1); mb=L.loc[g,b].mean(axis=1); v=L.loc[g,s]
        pred=int(((v-ma)**2).sum()<((v-mb)**2).sum()); ok+= pred==labels[s]
    return ok
obs=loo_acc(y); print('5b: LOO correct on 6 undisputed: %d/6'%obs)
cnt=[];
for A in itertools.combinations(und,3):
    lab={s:int(s in A) for s in und}; cnt.append(loo_acc(lab))
cnt=np.array(cnt); print('permutation over 20 labelings: P(LOO correct >= %d) = %.3f; distribution %s'%(obs,(cnt>=obs).mean(),np.bincount(cnt,minlength=7)))
c,da,db=classify(x,und); print('disputed sample: nearest centroid = %s (distance to laminin %.2f, to non-coated %.2f)'%('LAMININ' if c else 'non-coated',da,db))
# time confound check: the same classifier trained on laminin vs non-coated at 24h/1g only vs 1h
print('note: non-coated training samples include 1 h; laminin training samples have no 1 h sample')
