# V5-A: sample-by-sample numeric comparison of NASA processed tables for OSD-46 vs OSD-320
import pandas as pd, numpy as np
p46='data/OSD-46/GLDS-46_array_normalized_expression_probeset_GLmicroarray.csv'
p320='data/OSD-320/GLDS-320_array_normalized_expression_probeset_GLmicroarray.csv'
a=pd.read_csv(p46);b=pd.read_csv(p320)
print(a.shape,b.shape)
print("probeset id identical order:",(a.ProbesetID.values==b.ProbesetID.values).all() if a.shape[0]==b.shape[0] else 'n/a')
sa=[c for c in a.columns if c.startswith('GSM')];sb=[c for c in b.columns if c.startswith('GSM')]
A=a.set_index('ProbesetID')[sa];B=b.set_index('ProbesetID')[sb]
A.columns=[c.split('_')[0] for c in A.columns]
common=A.index.intersection(B.index);print("probesets common",len(common))
A=A.loc[common];B=B.loc[common]
exact=0;rows=[]
for g in A.columns:
    x=A[g].values;y=B[g].values
    d=np.abs(x-y);r=np.corrcoef(x,y)[0,1]
    rows.append((g,d.max(),np.median(d),r,(x==y).mean()))
df=pd.DataFrame(rows,columns=['gsm','maxabs','medabs','pearson','frac_exact']);print(df.to_string())
print("samples with max abs diff<1e-9:",(df.maxabs<1e-9).sum(),"of",len(df))
# nearest-neighbour: is each 46 sample's best match in 320 the same GSM?
Am=A.values;Bm=B.values
from scipy.stats import spearmanr
C=np.corrcoef(Am.T,Bm.T)[:44,44:]
best=[B.columns[i] for i in C.argmax(1)]
print("best-match identical GSM:",sum(1 for g,bm in zip(A.columns,best) if g==bm),"of 44")
# annotation columns
for c in ['TAIR','SYMBOL','GENENAME','ENTREZID']:
    print(c,"identical:",(a[c].fillna('').values==b[c].fillna('').values).all() if a.shape[0]==b.shape[0] else 'shape differs')
