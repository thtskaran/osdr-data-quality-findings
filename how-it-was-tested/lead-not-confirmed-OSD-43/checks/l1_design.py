import pandas as pd, numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests
R=''
de=pd.read_csv(R+'data/OSD-43/GLDS-43_array_differential_expression_GLmicroarray.csv',low_memory=False).set_index('ProbesetID')
cols=[c for c in de.columns if c.startswith('Ecol_')];X=de[cols].values
C=X[:,:4];T=X[:,4:]
pt=stats.ttest_rel(T,C,axis=1).pvalue; pw=stats.ttest_ind(T,C,axis=1,equal_var=False).pvalue
for n,p in [('paired by rep number',pt),('Welch',pw)]:
    ok=~np.isnan(p); q=multipletests(p[ok],method='fdr_bh')[1]
    print(n,'raw p<0.05:',(p[ok]<0.05).sum(),'of',ok.sum(),'BH<0.05:',(q<0.05).sum(),'min BH',q.min())
# PCA of samples
Z=X-X.mean(1,keepdims=True); u,s,vt=np.linalg.svd(Z.T-Z.T.mean(0),full_matrices=False)
print('PC1,PC2 var share',(s**2/np.sum(s**2))[:3].round(3))
for n,v in zip(cols,u[:,:2]*s[:2]): print(n.replace('Ecol_K-12MG1655_',''),v.round(2))
# p-value histogram of NASA limma
p=de['P.value_(uG with clinorotation)v(1G on Earth)']
print('limma raw p deciles',np.quantile(p,[.05,.25,.5,.75,.95]).round(3))
