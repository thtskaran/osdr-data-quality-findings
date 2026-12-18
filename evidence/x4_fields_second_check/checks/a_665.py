import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250)
for n in [665,525,576]:
  for fn,df in read(n,'s'):
    dc=[c for c in df.columns if 'Euthanasia Date' in c][0]
    fc='Factor Value[Spaceflight]'
    exp={'Ground Control':'17-Jan-2021','Space Flight':'14-Jan-2021','Vivarium Control':'20-Jan-2021'}
    bad=df[df.apply(lambda r:r[dc]!=exp[r[fc]],axis=1)]
    print(n,len(bad))
    cols=['Sample Name',fc,dc]+[c for c in df.columns if 'Age at' in c or 'Date' in c and c!=dc]
    print(bad[cols].to_string())
