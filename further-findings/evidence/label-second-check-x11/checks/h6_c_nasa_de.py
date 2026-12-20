import pandas as pd
d=pd.read_csv('data/OSD-901/GLDS-730_rna_seq_differential_expression_GLbulkRNAseq.csv')
cols=[c for c in d.columns if c.startswith('Log2fc_') or c.startswith('Adj.p')]
print(cols)
sub=d[d.SYMBOL.isin(['Fgf21','Gm15562','Bsnd','Gm7097'])]
print(sub[['SYMBOL','GSM8596801','GSM8596802','GSM8596803','GSM8596804','GSM8596805','GSM8596806','Log2fc_(Space Flight)v(Ground Control)','P.value_(Space Flight)v(Ground Control)']].to_string())
print('genes with adj p<0.05:',int((d['Adj.p.value_(Space Flight)v(Ground Control)']<0.05).sum()), 'of',len(d))
