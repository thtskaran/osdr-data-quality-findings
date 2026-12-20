# OSD-255: tissue marker test on NASA's normalised counts. Retina: Rho, Sag, Pde6b, Rcvrn, Crx, Nrl, Gnat1 ; PGC-like ESC: Dppa3, Prdm1, Nanog, Pou5f1, Dppa5a.
# Pre-stated rule: retina if mean retina-marker count > 100 x mean ESC-marker count.
import pandas as pd
d=pd.read_csv('data/OSD-255/GLDS-255_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
import csv
# gene ids: Ensembl mouse
g={'Rho':'ENSMUSG00000030324','Sag':'ENSMUSG00000026228','Pde6b':'ENSMUSG00000029602','Rcvrn':'ENSMUSG00000021411','Crx':'ENSMUSG00000041578','Nrl':'ENSMUSG00000040632','Gnat1':'ENSMUSG00000032258','Dppa3':'ENSMUSG00000046323','Prdm1':'ENSMUSG00000038151','Nanog':'ENSMUSG00000012396','Pou5f1':'ENSMUSG00000024406','Dppa5a':'ENSMUSG00000078606'}
print(d.loc[[v for v in g.values() if v in d.index]].rename(index={v:k for k,v in g.items()}).round(0).astype(int).to_string())
