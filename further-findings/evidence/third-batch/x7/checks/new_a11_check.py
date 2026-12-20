"""NEW candidate check (OSD-476): the paper states Apollo 11 had n = 3 for the transcriptome (one replicate gave
no viable RNA), while GEO and NASA carry four Apollo 11 samples. Part A (in d2_a) showed the authors' reported
L1vsJSC1 log fold changes are reproduced when GSM5691024 (P4L12078) is left out. Here: how does GSM5691024
compare with the other Apollo 11 samples and with the JSC-1A reps 1-4 by expression (Pearson r of log2
normalised counts), and its QC values. No differential-expression run.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import de_lib as L

D = 'data/OSD-476/'
st = pd.read_csv(D + 'GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
counts = L.read_counts(D + 'GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))
c = L.expr_filter(counts, 10, 3)
ln = L.log_norm(c)
cor = ln.corr()
A11 = list(st.index[st.condition == 'Apollo.11.regolith'])
J14 = ['GSM5691011', 'GSM5691015', 'GSM5691019', 'GSM5691023']
for s in A11:
    others = [x for x in A11 if x != s]
    print(f'{s}: mean r with other A11 {cor.loc[s, others].mean():.4f}; with JSC reps 1-4 {cor.loc[s, J14].mean():.4f}; '
          f'with A12+A17 {cor.loc[s, list(st.index[st.condition.isin(["Apollo.12.regolith", "Apollo.17.regolith"])])].mean():.4f}')
qc = pd.read_csv(D + 'GLDS-476_rna_seq_qc_metrics_GLbulkRNAseq.csv', index_col='sample')
cols = [x for x in ('read_depth', 'rrna_contamination', 'rin', 'gene_detected_gt10') if x in qc.columns]
cols += [x for x in qc.columns if 'uniquely' in x.lower() or 'mapped_percent' in x.lower()][:3]
print(qc.loc[A11, cols].to_string())
