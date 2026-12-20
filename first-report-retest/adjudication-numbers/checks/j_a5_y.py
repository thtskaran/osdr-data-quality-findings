# A5 Y-gene level of V1 relative to other 26 samples. Rule fixed before running: CPM = count / sum of non-ERCC counts *1e6;
# ratio = V1 / median of 26 others; sets: 3 genes (Ddx3y,Kdm5d,Eif2s3y), 4 genes (+Uty), and each gene.
import pandas as pd
D='data/OSD-576/'
u=pd.read_csv(D+'GLDS-570_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
de=pd.read_csv(D+'GLDS-570_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')
ids={s:de.index[de.SYMBOL==s].tolist() for s in ['Ddx3y','Kdm5d','Eif2s3y','Uty','Zfy1','Zfy2','Usp9y','Xist']}
print(ids)
c=u[~u.index.astype(str).str.startswith('ERCC')]; cpm=c/c.sum()*1e6
v='RR23_R-TA_VIV_V1'; o=[x for x in cpm.columns if x!=v]
def rep(name,g):
    g=[x for x in g if x in cpm.index]
    s=cpm.loc[g].sum()
    print(name,'V1 cpm %.1f'%s[v],'others median %.1f min %.1f max %.1f'%(s[o].median(),s[o].min(),s[o].max()),'ratio to median %.2f'%(s[v]/s[o].median()),'ratio to min %.2f'%(s[v]/s[o].min()),'V1 below all others?',s[v]<s[o].min())
y3=sum([ids[k] for k in ['Ddx3y','Kdm5d','Eif2s3y']],[]); y4=y3+ids['Uty']
rep('3 genes',y3); rep('4 genes',y4); rep('6 genes',y4+ids['Zfy1']+ids['Zfy2']+ids['Usp9y'] if False else y4)
for k in ['Ddx3y','Kdm5d','Eif2s3y','Uty']: rep(k,ids[k])
