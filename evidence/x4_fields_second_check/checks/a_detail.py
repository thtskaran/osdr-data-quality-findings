import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
for n in [463,464,465,506,512,513,515,525,576,665,666,770]:
    for fn,df in read(n,'s'):
        dc=[c for c in df.columns if 'Euthanasia Date' in c][0]
        fc=[c for c in df.columns if c.startswith('Factor Value')]
        print('==',n,fn,fc)
        print(df.groupby(fc+[dc]).size())
