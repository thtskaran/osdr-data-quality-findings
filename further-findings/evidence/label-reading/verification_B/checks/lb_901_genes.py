# OSD-901: the paper (Stem Cell Reports 2025, PMC12447337) states: "Fgf21 was downregulated in Space GS cells, while Gm15562 was expressed only in Ground GS cells according to RNA-seq data".
# Prediction stated before run: the three samples that NASA labels Space Flight (GSM8596804-06) vs Ground (801-03). Whichever labelling puts Gm15562 only in "Ground" and Fgf21 lower in "Space" agrees with the paper.
import pandas as pd
R=''
n=pd.read_csv(R+'data/OSD-901/GLDS-730_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
tab=pd.read_csv(R+'data/OSD-901/GLDS-730_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
sym=pd.read_csv(R+'data/OSD-901/GLDS-730_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=lambda c:c in('ENSEMBL','SYMBOL'),index_col=0)
for g in ['Gm15562','Fgf21','Bsnd','Gm7097','Trp53','Rad51','Pten','Cdkn1a','Mdm2']:
    ids=sym.index[sym.SYMBOL==g]
    for i in ids:
        print(g,i,'STAR counts 801..806:',n.loc[i].tolist() if i in n.index else 'NA','| normalized:',[round(x,1) for x in tab.loc[i]] if i in tab.index else 'NA')
