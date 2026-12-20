import pandas as pd, numpy as np
d='data/OSD-426/'
q=pd.read_csv(d+'GLDS-426_rna_seq_qc_metrics_GLbulkRNAseq.csv')
print([c for c in q.columns][:80])
cols=[c for c in q.columns if any(k in c.lower() for k in ['sample','read_depth','rrna','gene_detected','align','map','assign','unique','star','rseqc','percent','multi'])]
pd.set_option('display.width',250); pd.set_option('display.max_columns',50)
print(q[cols].round(2).to_string())
r=pd.read_csv(d+'GLDS-426_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
s=pd.read_csv(d+'GLDS-426_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
print(s.shape, r.shape)
t=pd.DataFrame({'RSEM_total':r.sum(),'STAR_total':s.sum(),'genes_gt10':(r>10).sum(),'genes_gt0':(r>0).sum()})
print(t.round(0))
t.to_csv('third-batch/x6/checks/c2_count_totals.csv')
# correlation of EU190 to others (log counts)
l=np.log2(r+1); print(l.corr(method='spearman')['EU190'].round(3))
print(s.head(3)); print(s.iloc[:5].index.tolist())
