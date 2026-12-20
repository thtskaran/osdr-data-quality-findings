import pandas as pd, numpy as np
D='data/OSD-418/'
u=pd.read_csv(D+'GLDS-418_rna_seq_RSEM_Unnormalized_Counts.csv',index_col=0)
print(u.shape, list(u.columns))
a,b='MM_GST_PWB100_571576','MM_GST_PWB40_571577'
print('equal genes',int((u[a]==u[b]).sum()),'of',len(u),'totals',u[a].sum(),u[b].sum(),abs(u[a].sum()-u[b].sum()))
mx=0
for c in u.columns:
    for d in u.columns:
        if c<d and {c,d}!={a,b}:
            e=(u[c]==u[d]).mean(); mx=max(mx,e)
print('max agreement other pairs',mx)
n=pd.read_csv(D+'GLDS-418_rna_seq_Normalized_Counts.csv',index_col=0)
print('normalised diff max abs',(n[a]-n[b]).abs().max())
