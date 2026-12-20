# OSD-288: strain test. C57BL/6J carries a deletion of Nnt exons 7-11 (loss of function; much lower Nnt mRNA); C57BL/6N carries intact Nnt.
# Pre-stated rule: a sample is 6J-like if its Nnt normalised count is < 50% of the median of the samples with the highest Nnt (6N-like).
import pandas as pd,csv
D='data/OSD-288/'
n=pd.read_csv(D+'GLDS-288_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
st=pd.read_csv(D+'GLDS-288_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
nnt='ENSMUSG00000025453'
print(st['condition'].to_string())
print(n.loc[nnt].round(0).to_string())
# also compare with other stable-expression gene Gapdh ENSMUSG00000057666, Actb ENSMUSG00000029580
for g,i in (('Gapdh','ENSMUSG00000057666'),('Actb','ENSMUSG00000029580')): print(g,n.loc[i].round(0).tolist())
