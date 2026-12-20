# A9: sample columns (Mmus_*) and rows of every GLbulkRNAseq table of OSD-246; which hold F7.
import pandas as pd, glob, os
D='data/OSD-246/'
for f in sorted(glob.glob(D+'GLDS-246_rna_seq_*GLbulkRNAseq.csv')):
    h=pd.read_csv(f,nrows=0).columns
    m=[c for c in h if c.startswith('Mmus_')]
    if m: print(os.path.basename(f),'sample cols',len(m),'F7 present',any(c.endswith('Rep5_F7') for c in m),'rows',sum(1 for _ in open(f))-1)
    else:
        d=pd.read_csv(f,index_col=0); print(os.path.basename(f),'rows',len(d),'any F7 in index',any(str(i).endswith('Rep5_F7') for i in d.index))
