import pandas as pd, numpy as np, hashlib
R="data/OSD-455/"
d=pd.read_csv(R+"GLDS-455_array_normalized_expression_GLmicroarray.csv",low_memory=False)
cols=[c for c in d.columns if c.startswith("GSM")]
X=d[cols].astype(float).values
print("rows",X.shape[0],"sample columns",len(cols))
# 1. exact: hash of full column (NaN-aware)
h={}
for i,c in enumerate(cols): h.setdefault(hashlib.md5(np.nan_to_num(X[:,i],nan=-9999).tobytes()).hexdigest(),[]).append(c)
print("exact-identical column groups:",[v for v in h.values() if len(v)>1])
# 2. all pairs: correlation and max abs diff / fraction identical values
Xn=np.where(np.isnan(X),np.nanmean(X,axis=0),X)
C=np.corrcoef(Xn.T); np.fill_diagonal(C,0)
idx=np.dstack(np.unravel_index(np.argsort(-C.ravel()),C.shape))[0][:20:2]
print("top pairs by Pearson r:")
for i,j in idx:
    a,b=X[:,i],X[:,j]; m=~np.isnan(a)&~np.isnan(b)
    print(cols[i],cols[j],"r=%.6f"%C[i,j],"max|diff|=%.6g"%np.max(np.abs(a[m]-b[m])),"identical values frac=%.4f"%np.mean(a[m]==b[m]))
# distribution of the nearest-neighbour r
nn=C.max(axis=1); print("median nearest-neighbour r %.4f; 2nd largest %.4f"%(np.median(nn),np.sort(C.ravel())[-3]))
# 3. also pairs identical after rank / constant shift: check max-diff for pairs with r>0.9999
ii,jj=np.where(np.triu(C>0.9999,1))
for i,j in zip(ii,jj):
    a,b=X[:,i],X[:,j]; m=~np.isnan(a)&~np.isnan(b); print("r>0.9999:",cols[i],cols[j],np.max(np.abs(a[m]-b[m])))
