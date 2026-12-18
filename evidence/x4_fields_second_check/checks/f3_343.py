import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',70)
for fn,df in read(343,'s'):
    print(fn,len(df)); print([c for c in df.columns if not c.startswith(('Term','Unit'))])
    fc=[c for c in df.columns if c.startswith('Factor')]
    m=df[df['Sample Name'].str.contains('22')]
    print(m[['Source Name','Sample Name']+fc].to_string())
    print(df.groupby(fc).size())
for fn,df in read(343,'a'):
    print(fn,len(df)); print(df.columns.tolist()[:12])
