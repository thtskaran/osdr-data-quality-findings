import pandas as pd
D='data/'
for osd in [244,515]:
    de=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_differential_expression_GLbulkRNAseq.csv',index_col=0,low_memory=False)
    print(osd,de.shape)
    for c in [c for c in de.columns if c.startswith('Adj.p.value')]:
        if 'Space Flight' in c and 'Ground Control' in c:
            print('  ',c,int((de[c]<0.05).sum()))
    st=pd.read_csv(D+f'OSD-{osd}/GLDS-{osd}_rna_seq_SampleTable_GLbulkRNAseq.csv'); print(st.iloc[:,1].value_counts().to_string())
