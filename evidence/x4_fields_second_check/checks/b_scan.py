import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',60)
sid='Comment[ALSDA Biospecimen Subject ID]'
for n in [137,161,162,163,270,352]:
  for fn,df in read(n,'s'):
    fc=[c for c in df.columns if c.startswith('Factor')][0]
    print('==',n,fn,len(df))
    print(df.groupby([fc])[sid].apply(lambda s: sorted(set(s))).to_string())
    m=df[df[sid].isin(['549','550'])]
    print(m[['Source Name','Sample Name',fc,sid,'Characteristics[Material Type]']].to_string())
