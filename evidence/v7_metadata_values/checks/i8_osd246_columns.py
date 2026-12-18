"""OSD-246 (rRNArm): first-chunk DE-table sample columns differ from Normalized_Counts_rRNArm file by up to 1553. Find out per sample whether the DE column equals (norm column + 1) of the same
sample, of ANOTHER sample (label swap), or neither; also for the non-rRNArm pair."""
import pandas as pd, numpy as np
d='<project>/data/OSD-246/'
for tag in ('rRNArm_',''):
    de=pd.read_csv(d+f'GLDS-246_rna_seq_differential_expression_{tag}GLbulkRNAseq.csv',nrows=3000,low_memory=False).set_index('ENSEMBL')
    nm=pd.read_csv(d+f'GLDS-246_rna_seq_Normalized_Counts_{tag}GLbulkRNAseq.csv',low_memory=False)
    nm=nm.set_index(nm.columns[0]).reindex(de.index)
    samp=[c for c in nm.columns if c in de.columns]
    print('==',tag or 'main','samples',len(samp),'rows',len(de))
    for s in samp:
        a=de[s].values-1; best=None
        for t in samp:
            diff=np.nanmax(np.abs(a-nm[t].values))
            if best is None or diff<best[1]: best=(t,diff)
        same=np.nanmax(np.abs(a-nm[s].values))
        print(f'  {s}: max|DE-1 - norm[{s}]|={same:.4f}  best match column={best[0]} ({best[1]:.4f})','' if best[0]==s else '  <-- DIFFERENT SAMPLE')
