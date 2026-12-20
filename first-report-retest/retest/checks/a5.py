import pandas as pd, numpy as np
D='data/OSD-576/'
u=pd.read_csv(D+'GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(u.shape)
v='RR23_R-TA_VIV_V1'
print([c for c in u.columns if 'V1' in c])
oth=[c for c in u.columns if c!=v]
for n,g in [('Myh4','ENSMUSG00000057003'),('Xist','ENSMUSG00000086503'),('Ddx3y','ENSMUSG00000069045'),('Kdm5d','ENSMUSG00000056673'),('Eif2s3y','ENSMUSG00000069049')]:
    print(n,'V1',u.loc[g,v],'others min/med/max',u.loc[g,oth].min(),u.loc[g,oth].median(),u.loc[g,oth].max())
cpm=u/u.sum()*1e6
ys=['ENSMUSG00000069045','ENSMUSG00000056673','ENSMUSG00000069049']
print('Y sum cpm V1',cpm.loc[ys,v].sum(),'others median',cpm.loc[ys,oth].sum().median(), 'ratio',cpm.loc[ys,v].sum()/cpm.loc[ys,oth].sum().median())
print('Xist others >6?',(u.loc['ENSMUSG00000086503',oth]>6).sum(), 'max',u.loc['ENSMUSG00000086503',oth].max())
print('Myh4 others min',u.loc['ENSMUSG00000057003',oth].min())
print('n others',len(oth))
st=pd.read_csv(D+'GLDS-570_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0); print(st.condition.value_counts().to_string())
de=pd.read_csv(D+'GLDS-570_rna_seq_differential_expression_GLbulkRNAseq.csv',index_col=0,low_memory=False)
for c in de.columns:
    if c.startswith('Adj.p'): print(c[12:],int((de[c]<0.05).sum()))
