import pandas as pd
D='data/'
for osd in [244,515]:
    u=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0,nrows=3)
    st=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
    n=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0,nrows=3)
    print(osd,'counts cols',u.shape[1],'normalized cols',n.shape[1],'sampletable rows',st.shape[0])
    print(' in counts not in sampletable:',[c for c in u.columns if c not in st.index])
    print(' in sampletable not in counts:',[c for c in st.index if c not in u.columns])
    de=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_differential_expression_GLbulkRNAseq.csv',nrows=2)
    print(' DE sample cols:',len([c for c in de.columns if c in u.columns or c.startswith('Mmus')]))
    print(' counts vs normalized same cols:',list(u.columns)==list(n.columns))
