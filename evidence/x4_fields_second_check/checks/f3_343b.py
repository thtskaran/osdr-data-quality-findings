import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
df=read(343,'s')[0][1]
df['mode']=df['Sample Name'].str.extract(r'_(POS|NEG)_')[0]
df['n']=df['Sample Name'].str.extract(r'_(\d+)$')[0].astype(int)
df['srcgrp']=df['Source Name'].str.extract(r'^([A-Za-z]+)')[0]
print(pd.crosstab(df.srcgrp,df['Factor Value[Spaceflight]']))
print(df[df.srcgrp.map({'GC':'Ground Control','F':'Space Flight','FLT':'Space Flight'})!=df['Factor Value[Spaceflight]']][['Source Name','Sample Name','Factor Value[Spaceflight]','Comment[Animal ID]','Factor Value[Tissue]']])
print(df.sort_values('n')[['n','mode','Source Name','Comment[Animal ID]','Factor Value[Spaceflight]','Factor Value[Tissue]']].to_string())
