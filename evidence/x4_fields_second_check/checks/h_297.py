import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd, gzip
pd.set_option('display.width',300); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',100)
df=read(297,'s')[0][1]
print(df.shape)
cols=[c for c in df.columns if not c.startswith(('Term','Unit'))]
print(cols)
for c in cols:
    if c in('Source Name','Sample Name'): continue
    print('--',c, df[c].value_counts().to_dict())
print(df[['Sample Name']+[c for c in cols if 'ravity' in c or 'Factor' in c or 'uration' in c]].to_string())
# series matrix
with gzip.open(ROOT+'/data/OSD-297/GLDS-297_microarray_GSE101299_series_matrix.txt.gz','rt') as f:
    for line in f:
        if line.startswith('!Sample_') and 'data_row' not in line or line.startswith('!Series'):
            print(line[:400].rstrip())
        if line.startswith('"ID_REF"') or line.startswith('!series_matrix_table_begin'): break
