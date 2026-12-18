import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',60)
for n in [970,969]:
    for fn,df in read(n,'s'):
        print('== s',n,fn,len(df)); print([c for c in df.columns if not c.startswith(('Term','Unit'))])
        print(df[['Source Name','Sample Name']].to_string())
    for fn,df in read(n,'a'):
        print('== a',n,fn,len(df)); print(df.columns.tolist())
        c=[x for x in ['Sample Name','Extract Name','Assay Name','Raw Data File','Derived Data File'] if x in df.columns]
        print(df[c].to_string())
