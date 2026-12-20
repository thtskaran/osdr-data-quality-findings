import pandas as pd, numpy as np
d='data/OSD-217/'
c=pd.read_csv(d+'GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
print(c.shape)
for g in ['AT1G67090','AT3G62680']:
    print(g); 
    for k in ['root_GC','root_FLT','leaf_GC','leaf_FLT']:
        v=c.loc[g,[x for x in c.columns if k in x]]
        print(' ',k,v.min(),v.max(), list(v))
n=pd.read_csv(d+'GLDS-217_rna_seq_Normalized_Counts.csv',index_col=0)
m=n[n.mean(axis=1)>20]
print('genes>20',m.shape)
cor=np.corrcoef(np.log2(m.values+1).T) if False else m.corr().values
cols=list(m.columns)
org=lambda x:'root' if 'root' in x else 'leaf'
true={x:('leaf' if (org(x)=='root' and 'FLT' in x) else 'root' if (org(x)=='leaf' and 'GC' in x) else org(x)) for x in cols}
same=[];diff=[]
for i in range(12):
  for j in range(i+1,12):
    (same if true[cols[i]]==true[cols[j]] else diff).append(cor[i,j])
print('Pearson linear: same min',min(same),'diff max',max(diff))
lm=np.log2(m+1).corr().values
same=[];diff=[]
for i in range(12):
  for j in range(i+1,12):
    (same if true[cols[i]]==true[cols[j]] else diff).append(lm[i,j])
print('log: same min',min(same),'diff max',max(diff))
# using nominal labels
same=[];diff=[]
for i in range(12):
  for j in range(i+1,12):
    (same if org(cols[i])==org(cols[j]) else diff).append(cor[i,j])
print('nominal same min',min(same),'max',max(same),'diff max',max(diff))
de=pd.read_csv(d+'GLDS-217_rna_seq_differential_expression.csv',index_col=0)
print(de.shape)
import re
for col in [x for x in de.columns if x.startswith('Adj.p')]:
    k=col[len('Adj.p.value_'):]
    l=de['Log2fc_'+k]
    sig=de[col]<0.05
    print(k,'adj<.05',int(sig.sum()),' & |lfc|>1',int((sig&(l.abs()>1)).sum()))
print('RBCS1A lfc root',de.loc['AT1G67090',[x for x in de.columns if x.startswith('Log2fc_(root & Ground Control)v(root & Space')]])
