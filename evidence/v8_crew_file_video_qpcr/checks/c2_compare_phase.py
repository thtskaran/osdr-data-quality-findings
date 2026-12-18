import pandas as pd, numpy as np, re
D='<project>/data/OSD-952/'
s=pd.read_csv(D+'OSD-952_metadata_OSD-952-ISA/s_OSD-952.txt',sep='\t',dtype=str)
s=s[['Sample Name','Factor Value[Mission Time]','Parameter Value[Recording Date]','Parameter Value[Recording Time (UTC)]','Parameter Value[Recording Light Cycle]','Parameter Value[Filter Side]','Characteristics[Duration]']]
s.columns=['name','mission_day_s','date','time_utc','phase_meta','side','duration']
inf=pd.read_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c1_inference_file_summary.csv',dtype={'Day':str})
inf=inf.rename(columns={'original_file':'name','Day':'day_inf','phase':'phase_inf'})
print('names in sample table:',s.name.nunique(),'in inference:',inf.name.nunique(),'matched exactly:',len(set(s.name)&set(inf.name)))
print('only in sample table:',sorted(set(s.name)-set(inf.name))[:10],'only in inference:',sorted(set(inf.name)-set(s.name))[:10])
m=s.merge(inf,on='name',how='outer',indicator=True)
print(m._merge.value_counts())
m=m[m._merge=='both'].copy()
m['t']=pd.to_datetime(m.date+' '+m.time_utc,format='%d-%b-%Y %H:%M:%S')
m['hour']=m.t.dt.hour+m.t.dt.minute/60+m.t.dt.second/3600
m['phase_sched']=np.where((m.hour>=6)&(m.hour<18),'Light','Dark')
# time from file name
m['fn_time']=m.name.str.extract(r'^d?\d+_(\d\d-\d\d-\d\d)_')[0].str.replace('-',':')
print('name time != sample time:',(m.fn_time!=m.time_utc).sum()); print(m[m.fn_time!=m.time_utc][['name','date','time_utc','fn_time']].to_string())
m['fn_prefix']=m.name.str.extract(r'^d?(\d+)_')[0].astype(int)
m['mission_day_s']=m.mission_day_s.astype(int); m['day_inf']=m.day_inf.astype(int)
print('prefix-1 == mission day (sample):',(m.fn_prefix-269==m.mission_day_s).mean(),'; Day in inference == sample mission day:',(m.day_inf==m.mission_day_s).mean())
print('Contingency meta vs inference'); print(pd.crosstab(m.phase_meta,m.phase_inf))
print('meta vs schedule'); print(pd.crosstab(m.phase_meta,m.phase_sched))
print('inference vs schedule'); print(pd.crosstab(m.phase_inf,m.phase_sched))
dis=m[m.phase_meta!=m.phase_inf]; bad=m[m.phase_inf!=m.phase_sched]; badm=m[m.phase_meta!=m.phase_sched]
print('\nDisagree meta vs inference:',len(dis)); print('Inference contradicts schedule:',len(bad)); print('Metadata contradicts schedule:',len(badm))
cols=['t','name','mission_day_s','day_inf','phase_meta','phase_inf','phase_sched','rows']
print('\n--- meta != inference ---'); print(dis[cols].sort_values('t').to_string())
print('\n--- inference != schedule ---'); print(bad[cols].sort_values('t').to_string())
print('\n--- meta != schedule ---'); print(badm[cols].sort_values('t').to_string())
print('\nboundary-near clips (within 15 min of 06:00 or 18:00):'); 
near=m[((m.hour-6).abs()<0.25)|((m.hour-18).abs()<0.25)]; print(near[cols].sort_values('t').to_string())
m.drop(columns=['_merge']).to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c2_merged_clips.csv',index=False)
print('\nhour distribution of light/dark (meta):')
print(m.groupby('phase_meta').hour.describe()); print(m.groupby('phase_inf').hour.describe())
