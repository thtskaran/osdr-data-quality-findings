import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_columns',50)
d='data/OSD-936/'
q=pd.read_csv(d+'GLDS-764_rna_seq_qc_metrics_Ground_GLbulkRNAseq.csv')
print(q.columns[:6].tolist()); 
print(q.iloc[:,0].tolist())
for c in q.columns:
    lc=c.lower()
    if any(k in lc for k in ['percent_assigned','percent_aligned','uniquely','total_reads','percent_gc','percent_dups','total_sequences','rrna','percent_fail','duplicat','insert','5_3','genes_detected','tin','median_tin']) :
        print(c, q[c].round(3).tolist())
print(pd.read_csv(d+'GLDS-764_rna_seq_contrasts_Ground_GLbulkRNAseq.csv').T.to_string()[:1500])
r=pd.read_csv(d+'GLDS-764_rna_seq_bulkRNASeq_v2_runsheet_Ground.csv')
print(r[['Sample Name','Factor Value[Altered Gravity]','Factor Value[Altered Gravity Duration]','Factor Value[Coating]','read1_path']].to_string())
