import pandas as pd, numpy as np
d='data/OSD-217/'
for f in ['GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx','GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx']:
    x=pd.read_excel(d+f)
    print(f,x.shape); print(list(x.columns)[:30]); print(x.head(2).T.head(30))
