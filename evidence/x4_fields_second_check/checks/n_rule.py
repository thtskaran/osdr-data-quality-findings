import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
df=read(952,'s')[0][1]
d=df[['Sample Name','Factor Value[Mission Time]','Parameter Value[Recording Date]','Parameter Value[Recording Time (UTC)]','Parameter Value[Recording Light Cycle]']].copy()
d.columns=['sample','day_s','date','time','cycle_s']
d['dt']=pd.to_datetime(d.date+' '+d.time,format='%d-%b-%Y %H:%M:%S')
d['day_calc']=(d.dt.dt.normalize()-pd.Timestamp('2014-09-27')).dt.days
print('sample-table day == calendar days since 27-Sep-2014:',(d.day_s.astype(int)==d.day_calc).mean())
b=pd.read_csv(ROOT+'/data/OSD-952/LSDS-168_Behavioral Segmentation_inferences_aligned.csv',usecols=['Day','Light Cycle Phase','original_file']).drop_duplicates()
d=d.merge(b,left_on='sample',right_on='original_file')
print('behaviour-table day == calendar days:',(d.Day==d.day_calc).mean(),' mismatches:',d[d.Day!=d.day_calc]['sample'].tolist())
h=d.dt.dt.hour+d.dt.dt.minute/60
rule=((h>=6)&(h<18)).map({True:'Light',False:'Dark'})   # protocol: 0600-1800 GMT light
print('protocol rule (06:00-18:00 light) vs sample-table cycle: disagree',(rule!=d.cycle_s).sum(),'of',len(d))
print('protocol rule vs behaviour-table phase: disagree',(rule!=d['Light Cycle Phase']).sum(),'of',len(d))
print(d[rule!=d.cycle_s][['sample','cycle_s','Light Cycle Phase']].to_string())
rule2=(h<12).map({True:'Light',False:'Dark'})
print('clock-before-noon rule vs sample-table cycle: disagree',(rule2!=d.cycle_s).sum())
