import pandas as pd, glob, numpy as np
D='data/'
for osd,pat,sym in [(539,'GLDS-539_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',('XIST','RPS4Y1')),(516,'GLDS-516_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',('XIST','RPS4Y1'))]:
    x=pd.read_csv(D+f'OSD-{osd}/'+pat,index_col=0,low_memory=False)
    ids={'XIST':'ENSG00000229807','RPS4Y1':'ENSG00000129824'}
    t=pd.DataFrame({'XIST':x.loc[ids['XIST']],'RPS4Y1':x.loc[ids['RPS4Y1']]})
    print(osd,x.shape); print(t.round(1).T.to_string())
f=glob.glob(D+'OSD-160/*normalized_expression_probeset_GLmicroarray.csv')[0]
x=pd.read_csv(f,low_memory=False); k=x.columns[0]; print(list(x.columns[:10]))
sc=[c for c in x.columns if c.startswith('GSM')]
xi=x[x.iloc[:,:12].astype(str).apply(lambda r:'1436936_s_at' in r.values,axis=1)][sc]; dd=x[x.iloc[:,:12].astype(str).apply(lambda r:'1426438_at' in r.values,axis=1)][sc]
t=pd.DataFrame({'Xist':xi.iloc[0],'Ddx3y':dd.iloc[0]}); print(t.round(1).T.to_string())
