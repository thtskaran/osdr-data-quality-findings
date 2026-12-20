import pandas as pd, numpy as np
d=pd.read_csv('data/OSD-901/GLDS-730_rna_seq_differential_expression_GLbulkRNAseq.csv')
g=['GSM8596801','GSM8596802','GSM8596803','GSM8596804','GSM8596805','GSM8596806']
L='Log2fc_(Space Flight)v(Ground Control)'; P='Adj.p.value_(Space Flight)v(Ground Control)'
print(d.loc[d[P]<0.05,['SYMBOL']+g+[L,P]].to_string())
print(d.sort_values('P.value_(Space Flight)v(Ground Control)').head(8)[['SYMBOL']+g+[L,'P.value_(Space Flight)v(Ground Control)']].to_string())
# sex / batch / identity markers in normalised counts
for s in ['Xist','Tsix','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Sry','Ddx4','Zbtb16','Gfra1','Pou5f1','Thy1','Dazl','Hba-a1','Hbb-bs','Col1a1','Acta2','Cdkn1a','Mdm2','Phlda3','Gdf15']:
    r=d[d.SYMBOL==s]
    if len(r): print(s,[round(x,1) for x in r.iloc[0][g].tolist()])
