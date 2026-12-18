import pandas as pd, numpy as np, glob, os
d='data/OSD-246/'
ref=None
for f in sorted(glob.glob(d+'*.csv')):
    if 'trimming' in f or 'multiqc' in f: continue
    h=pd.read_csv(f,nrows=0).columns.tolist()
    sm=[c for c in h if c.startswith('Mmus_')]
    n=sum(1 for _ in open(f))-1
    print(os.path.basename(f)[:75].ljust(76),'rows',str(n).rjust(6),'sample cols',len(sm),' has FLT_LAR_Rep5_F7:', 'Mmus_C57-6T_SPL_FLT_LAR_Rep5_F7' in sm)
r=pd.read_csv(d+'GLDS-246_rna_seq_bulkRNASeq_v2_runsheet.csv'); print('runsheet rows',len(r), 'has Rep5_F7', r['Sample Name'].str.contains('FLT_LAR_Rep5').any())
print(r[r['Sample Name'].str.contains('FLT_LAR_Rep5')].T.head(8).to_string()[:600])
qc=pd.read_csv(d+'GLDS-246_rna_seq_qc_metrics_GLbulkRNAseq.csv'); print(qc.shape); print(qc.iloc[:,:4].head(3).to_string()[:500])
print(open(d+'GLDS-246_rna_seq_processed_md5sum_GLbulkRNAseq.tsv').read()[:100])
import subprocess
