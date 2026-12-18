import pandas as pd
d=pd.read_csv('data/OSD-457/GLDS-457_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
rs=pd.read_csv('data/OSD-457/GLDS-457_rna_seq_bulkRNASeq_v2_runsheet.csv').set_index('Sample Name')
g='ENSMUSG00000025453'
print(g in d.index)
cpm=d.loc[g]/d.sum()*1e6
x=pd.DataFrame({'cpm':cpm,'tissue':rs['Factor Value[Tissue]'],'geno':rs['Factor Value[Genotype]'],'reads':d.sum()})
print(x.groupby(['tissue','geno']).cpm.mean().unstack().round(1))
print(x[(x.tissue=='Kidney')&(x.geno=='Wild Type')].head(3))
print(rs[(rs['Factor Value[Tissue]']=='Kidney')].index[:6].tolist())
