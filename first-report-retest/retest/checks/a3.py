import pandas as pd, numpy as np
D='data/'
def idx(osd,glds,extra=''):
    u=pd.read_csv(D+f'OSD-{osd}/GLDS-{glds}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
    cpm=u/u.sum()*1e6
    th=['ENSMUSG00000061311','ENSMUSG00000025014','ENSMUSG00000032093','ENSMUSG00000023274']
    r=cpm.loc[th].div(cpm.loc[th].median(axis=1),axis=0).mean()
    return u,cpm,r.sort_values()
u,cpm,r=idx(244,244)
print('OSD-244 samples',u.shape[1])
print((r*100).round(0).head(14).to_string())
print('ten lowest max',r.iloc[9]*100,'11th',r.iloc[10]*100)
for s in r.index[:10]:
    print(s[-22:], {n:int(u.loc[g,s]) for n,g in [('Myh6','ENSMUSG00000040752'),('Acta1','ENSMUSG00000031972'),('Sftpc','ENSMUSG00000022097'),('Alb','ENSMUSG00000029368'),('Adipoq','ENSMUSG00000022878')]},
      {n:round(cpm.loc[g,s],1) for n,g in [('Myh6','ENSMUSG00000040752'),('Acta1','ENSMUSG00000031972'),('Sftpc','ENSMUSG00000022097'),('Alb','ENSMUSG00000029368'),('Adipoq','ENSMUSG00000022878')]})
print('medians cpm', {n:round(cpm.loc[g].median(),2) for n,g in [('Myh6','ENSMUSG00000040752'),('Acta1','ENSMUSG00000031972'),('Sftpc','ENSMUSG00000022097'),('Alb','ENSMUSG00000029368'),('Adipoq','ENSMUSG00000022878')]})
print('Rag1 raw lowest5',u.loc['ENSMUSG00000061311'].sort_values().head(5).astype(int).tolist(),'median',u.loc['ENSMUSG00000061311'].median())
print('Myh6 BSL_LAR_Rep4_B4',[ (c,u.loc['ENSMUSG00000040752',c]) for c in u.columns if 'BSL_LAR_Rep4' in c],'median',u.loc['ENSMUSG00000040752'].median())
print('groups of ten:'); 
for s in r.index[:10]: print(' ',s)
u,cpm,r=idx(515,515)
print('OSD-515 samples',u.shape[1], list(u.columns))
print((r*100).round(0).head(6).to_string())
for s in r.index[:3]:
    print(s,{n:round(cpm.loc[g,s],1) for n,g in [('Acta1','ENSMUSG00000031972'),('Myh6','ENSMUSG00000040752')]})
print('median cpm Acta1',cpm.loc['ENSMUSG00000031972'].median(),'Myh6',cpm.loc['ENSMUSG00000040752'].median())
