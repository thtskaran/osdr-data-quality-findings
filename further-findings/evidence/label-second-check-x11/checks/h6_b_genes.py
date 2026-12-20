# Test 2 (stated before running): the paper says Fgf21 is DOWN in Space GS cells and Gm15562 is expressed ONLY in Ground GS cells.
# Under assignment A (GEO titles: Space = GSM801-803) and B (GEO characteristics/NASA: Space = GSM804-806), which assignment reproduces both?
import pandas as pd, numpy as np
dep=pd.read_csv('downloads/rc.gz',sep='\t',index_col=1).drop(columns='gene_id')
for g in ['Fgf21','Gm15562','Bsnd','Gm7097','Trp53','Rad51','Pten','Egfp']:
    if g in dep.index:
        r=dep.loc[g]
        if isinstance(r,pd.DataFrame): r=r.sum()
        print(g,r.to_dict())
    else: print(g,'not in table')
# NASA counts by GSM
n=pd.read_csv('data/OSD-901/GLDS-730_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
dn=pd.read_csv('data/OSD-901/GLDS-730_rna_seq_differential_expression_GLbulkRNAseq.csv',nrows=3)
print(list(dn.columns)[:20])
