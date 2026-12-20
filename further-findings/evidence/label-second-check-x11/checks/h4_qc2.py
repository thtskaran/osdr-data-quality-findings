import pandas as pd
q=pd.read_csv('data/OSD-936/GLDS-764_rna_seq_qc_metrics_Ground_GLbulkRNAseq.csv')
print(q['sample'].tolist())
print(q[['sample','rrna_contamination','raw_total_sequences_f','uniquely_mapped_percent','raw_percent_gc_f']].to_string())
print([c for c in q.columns if 'rrna' in c.lower() or 'ribo' in c.lower()][:10])
f=pd.read_csv('data/OSD-936/GLDS-764_rna_seq_qc_metrics_FLT_GLbulkRNAseq.csv')
print(f[['sample','rrna_contamination','raw_total_sequences_f','uniquely_mapped_percent','raw_percent_gc_f']].to_string())
