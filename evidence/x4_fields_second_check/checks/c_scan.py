import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',60)
for n in [667,462,563,564,612,899,900]:
  for fn,df in read(n,'s'):
    fc=[c for c in df.columns if c.startswith('Factor')][0]
    ac=[c for c in df.columns if 'ge at' in c or 'Age' in c]
    print('==',n,fn,len(df),ac)
    print(df.groupby([fc]+ac).size().to_string())
    # mission cols
    for c in df.columns:
        if 'Launch' in c or 'Mission' in c or 'Duration' in c: print(c, df[c].unique()[:5])
