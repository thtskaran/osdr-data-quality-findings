import pandas as pd
V='<project>/research_notes/NASA record verification/v7_metadata_values/checks/i1_out/'
df=pd.read_csv(V+'all_combined.csv')
print('contrasts with >50% significant:',(df.frac_sig_padj05>0.5).sum(),' >80%:',(df.frac_sig_padj05>0.8).sum(),' of',len(df))
x=df[df.frac_sig_padj05>0.5]
print(x.groupby(['study','de_file']).agg(n=('contrast','count'),maxsig=('frac_sig_padj05','max')).to_string())
b=df[df.study=='OSD-588']
print(b.groupby('de_file').frac_sig_padj05.describe().to_string())
b2=b[b.de_file.str.contains('GLbulkRNAseq.csv')&~b.de_file.str.contains('rRNArm')]
b2=b2[(b2.group_A.str.contains('Adult')!=b2.group_B.str.contains('Adult'))]
print(b2[['contrast','frac_sig_padj05']].sort_values('frac_sig_padj05',ascending=False).head(12).to_string())
print(df[df.study=='OSD-188'][['contrast','frac_sig_padj05','n_A','n_B']].to_string())
