import pandas as pd, numpy as np
def STAR(s): return pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
def RSEM(s): return pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
A,B=STAR(218),STAR(281)
for c,d in [('SAMN06465268','SAMN06468813'),('SAMN06465172','SAMN06468836')]:
    x,y=A[c],B[d]; diff=(x-y)
    print(c,d,'total counts',x.sum(),y.sum(),'diff',x.sum()-y.sum(),'genes differing',(diff!=0).sum(),'max abs',diff.abs().max(),'rel total diff',round((x.sum()-y.sum())/x.sum(),6))
    print('  diff quantiles of nonzero:',diff[diff!=0].describe().round(1).to_dict())
Ar,Br=RSEM(218),RSEM(281)
for c,d in [('SAMN06465268','SAMN06468813'),('SAMN06465172','SAMN06468836'),('SAMN06465160','SAMN06468829')]:
    print('RSEM',c,d,'max abs diff',(Ar[c]-Br[d]).abs().max().round(3))
