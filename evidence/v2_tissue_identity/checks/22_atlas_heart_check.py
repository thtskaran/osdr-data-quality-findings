"""Soellner 2017 (E-MTAB-6081) sample 199_11_Heart: is it a heart? Correlation (log2 TPM+1, all genes with TPM>1 in any sample) with all 39 samples and marker TPMs."""
import numpy as np, pandas as pd
A='<project>/external/verification/v2_tissue_identity/atlas/'
t=pd.read_csv(A+'mouse_tpm.txt',sep='\t',index_col=0)
L=np.log2(t+1)
keep=(t>1).any(axis=1)
c=L[keep].corr()['199_11_Heart'].drop('199_11_Heart').sort_values(ascending=False)
print('top correlations of 199_11_Heart:'); print(c.head(6).round(3).to_string())
print('correlation with other Heart samples:',c[[x for x in c.index if 'Heart' in x]].round(3).to_dict())
print('correlation 199_10_Thymus vs 199_11_Heart: %.3f ; thymus vs thymus: %.3f'%(L[keep]['199_10_Thymus'].corr(L[keep]['199_11_Heart']),L[keep]['199_10_Thymus'].corr(L[keep]['199_23_Thymus'])))
for g,n in [('ENSMUSG00000040752','Myh6'),('ENSMUSG00000026414','Tnnt2'),('ENSMUSG00000032093','Cd3e'),('ENSMUSG00000025014','Dntt')]:
    print(n,{k:round(float(t.loc[g,k]),1) for k in ['199_10_Thymus','199_23_Thymus','199_36_Thymus','199_11_Heart','199_24_Heart','199_37_Heart']})
