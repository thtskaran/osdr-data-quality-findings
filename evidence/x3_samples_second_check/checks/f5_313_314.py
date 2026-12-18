import pandas as pd, numpy as np
def L(s,k): return pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_{k}_GLbulkRNAseq.csv',index_col=0)
for k in ['STAR_Unnormalized_Counts','RSEM_Unnormalized_Counts','Normalized_Counts']:
    A,B=L(313,k),L(314,k); g=A.index.intersection(B.index); sh=[c for c in A.columns if c in B.columns]
    print(k,'shape',A.shape,B.shape,'shared genes',len(g),'shared sample names',len(sh))
    for c in sh:
        d=(A.loc[g,c]-B.loc[g,c]).abs(); print('  ',c,'identical' if d.max()==0 else f'max abs diff {d.max():.3f}; genes differing {(d>0).sum()}; total A {A[c].sum():.0f} B {B[c].sum():.0f}')
