import sys,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
df=read(952,'s')[0][1]
d=df[['Sample Name','Factor Value[Mission Time]','Parameter Value[Recording Date]','Parameter Value[Recording Time (UTC)]','Parameter Value[Recording Light Cycle]','Parameter Value[light cycle]']].copy()
d.columns=['sample','day_s','date','time','cycle_s','protocol_cycle']
d['dt']=pd.to_datetime(d.date+' '+d.time,format='%d-%b-%Y %H:%M:%S')
print(d.protocol_cycle.value_counts().to_dict())
# behaviour table: per original_file, day and phase
b=pd.read_csv(ROOT+'/data/OSD-952/LSDS-168_Behavioral Segmentation_inferences_aligned.csv',usecols=['Day','Light Cycle Phase','original_file'])
bf=b.drop_duplicates()
print('behaviour table: clips',bf.original_file.nunique(),'rows with >1 (day,phase) per clip:',(bf.groupby('original_file').size()>1).sum())
m=d.merge(bf,left_on='sample',right_on='original_file',how='outer',indicator=True)
print(m._merge.value_counts().to_dict())
mm=m[m._merge=='both'].copy()
mm['day_s']=mm.day_s.astype(int)
print('clips in both:',len(mm),' day differs:',(mm.day_s!=mm.Day).sum(),' phase differs:',(mm.cycle_s!=mm['Light Cycle Phase']).sum())
print(mm[(mm.day_s!=mm.Day)|(mm.cycle_s!=mm['Light Cycle Phase'])][['sample','date','time','day_s','Day','cycle_s','Light Cycle Phase']].to_string())
print('--- clips at 26-29 Oct 2014')
x=d[(d.dt>='2014-10-24')].sort_values('dt')
print(x[['sample','date','time','day_s','cycle_s']].to_string())
# hour/cycle table: Dark clips by hour; Light clips by hour
d['h']=d.dt.dt.hour
print(pd.crosstab(d.h,d.cycle_s))
