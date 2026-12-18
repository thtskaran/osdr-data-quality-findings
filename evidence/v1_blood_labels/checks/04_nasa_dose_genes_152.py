import pandas as pd, numpy as np
a=pd.read_csv('data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv',low_memory=False)
samp=[c for c in a.columns if c.startswith('GSM')]
genes=['CDKN1A','DDB2','FDXR','GADD45A','BBC3','MDM2','PHPT1','SESN1','XPC','TNFRSF10B','AEN','ZMAT3','TRIAP1','PCNA','TNFSF4']
sub=a[a.SYMBOL.isin(genes)].groupby('SYMBOL')[samp].mean()
sg=pd.read_csv('data/OSD-152/GLDS-152_array_SampleTable_GLmicroarray.csv').set_index('sample')['group']
import re
lab=[re.search(r'& ([\d.]+) gray & (\d+) hour',sg[s]).groups() for s in samp]
sig=sub.reindex(['CDKN1A','DDB2','FDXR','GADD45A','BBC3','MDM2','PHPT1','SESN1','AEN','ZMAT3','TRIAP1','TNFRSF10B']).mean()
pd.set_option('display.width',250)
out=pd.DataFrame({'gsm':[s[:9] for s in samp],'dose':[l[0] for l in lab],'time':[l[1] for l in lab]})
for g in ['CDKN1A','DDB2','FDXR','GADD45A','BBC3','MDM2','PHPT1','SESN1']: out[g]=sub.loc[g].values.round(1)
out['sig13']=sig.values.round(2)
print(out.to_string())
out.to_csv('research_notes/NASA record verification/v1_blood_labels/checks/04_nasa_dose_genes_152.csv',index=False)
