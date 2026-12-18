# Behaviour fingerprint per clip from the inference table (fraction of frames with each predicted behaviour).
# Mice are nocturnal: dark-phase clips should show more crawling/circling/eating, light-phase more huddling.
import pandas as pd, numpy as np
D='<project>/data/OSD-952/'
cnt={}; frames={}
for ch in pd.read_csv(D+'LSDS-168_Behavioral Segmentation_inferences_aligned.csv',chunksize=1000000,dtype={'original_file':str,'predicted_behavior':str,'Day':str,'Light Cycle Phase':str}):
    g=ch.groupby(['original_file','predicted_behavior']).size()
    for k,v in g.items(): cnt[k]=cnt.get(k,0)+v
    m=ch.groupby('original_file').original_frame.max()
    for k,v in m.items(): frames[k]=max(frames.get(k,0),v+1)
c=pd.Series(cnt).unstack(fill_value=0); c['frames']=pd.Series(frames)
frac=c.drop(columns='frames').div(c.frames,axis=0)
mg=pd.read_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c2_merged_clips.csv')
mg=mg.set_index('name')
f=frac.join(mg[['phase_meta','phase_inf','phase_sched','time_utc','date']])
f['frames']=c.frames
pd.set_option('display.width',250,'display.max_columns',30)
beh=[b for b in frac.columns]
print('mean fraction of frames per behaviour, by group (clip-level mean):')
f['group']=np.where((f.phase_meta=='Light')&(f.phase_inf=='Dark'),'meta=Light,inf=Dark (10)',np.where((f.phase_inf=='Light')&(f.phase_sched=='Dark'),'both Light, 05:4x-05:5x (8)',np.where(f.phase_sched=='Light','Light (sched, rest)','Dark (sched)')))
print(f.groupby('group')[beh+['frames']].mean().round(3).to_string())
print(f.groupby('group').size())
print()
print(f[f.group.str.startswith(('meta','both'))][beh+['frames','time_utc','group']].round(3).to_string())
f.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c5_behaviour_fingerprint.csv')
