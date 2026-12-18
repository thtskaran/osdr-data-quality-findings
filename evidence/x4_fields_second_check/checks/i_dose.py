import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',60)
for n in [92,74,117,153]:
  for fn,df in read(n,'s'):
    print('=====',n,fn,len(df))
    cols=list(df.columns)
    for i,c in enumerate(cols):
        if 'ose' in c and not c.startswith('Term'):
            u=cols[i+1] if i+1<len(cols) else ''
            print(i,c,'| next:',u)
            sub=df[[c,u]] if u.startswith('Unit') else df[[c]]
            print(sub.value_counts().to_string())
