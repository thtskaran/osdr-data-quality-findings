import sys,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
df=read(952,'s')[0][1]
print(len(df)); print([c for c in df.columns if not c.startswith(('Term','Unit'))])
c=['Sample Name','Factor Value[Spaceflight]','Factor Value[Mission Time]','Parameter Value[Recording Date]','Parameter Value[Recording Time (UTC)]','Parameter Value[Recording Light Cycle]']
d=df[c].copy(); d.columns=['sample','grp','day','date','time','cycle']
d['dt']=pd.to_datetime(d.date+' '+d.time,format='%d-%b-%Y %H:%M:%S')
d['hour']=d.dt.dt.hour+d.dt.dt.minute/60
print(d.sort_values('dt').to_string())
print(d.groupby(['grp','cycle']).hour.agg(['min','max','count']))
