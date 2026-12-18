import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_colwidth',60); pd.set_option('display.max_rows',200)
for fn,df in read(771,'s'):
    print(fn,len(df))
    print([c for c in df.columns if not c.startswith('Term') and not c.startswith('Unit')])
    cols=['Sample Name']+[c for c in df.columns if c.startswith('Factor') or 'Age' in c or 'Duration' in c or 'Date' in c]
    print(df[cols].to_string())
