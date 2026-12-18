import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',50); pd.set_option('display.max_rows',200)
for n in [667,899]:
  for fn,df in read(n,'s'):
    print('==',n,fn,len(df))
    print([c for c in df.columns if not c.startswith('Term') and c!='Unit'])
    cols=['Sample Name']+[c for c in df.columns if c.startswith('Factor') or 'Age at E' in c or 'Date' in c or 'Duration' in c or 'Habitat' in c or 'Launch Mission' in c or 'Return' in c or 'Tissue' in c or 'Material' in c]
    print(df[cols].to_string())
