import pandas as pd, numpy as np, re
D='<project>/data/OSD-952/'
s=pd.read_csv(D+'OSD-952_metadata_OSD-952-ISA/s_OSD-952.txt',sep='\t',dtype=str)
print(s.shape); 
cols=['Sample Name','Factor Value[Mission Time]','Characteristics[Duration]','Parameter Value[Recording Date]','Parameter Value[Recording Time (UTC)]','Parameter Value[Filter Side]','Parameter Value[Recording Light Cycle]']
print(s[cols].head(12).to_string())
print(s['Parameter Value[Recording Light Cycle]'].value_counts())
print(s['Parameter Value[Recording Date]'].value_counts().sort_index())
print(s['Factor Value[Mission Time]'].value_counts().sort_index())
# inference table: per-file summary
chunks=pd.read_csv(D+'LSDS-168_Behavioral Segmentation_inferences_aligned.csv',chunksize=500000,dtype={'original_file':str,'Light Cycle Phase':str,'predicted_behavior':str,'Day':str})
agg={}
for ch in chunks:
    g=ch.groupby(['original_file','Day','Light Cycle Phase']).size()
    for k,v in g.items(): agg[k]=agg.get(k,0)+v
inf=pd.DataFrame([(a,b,c,n) for (a,b,c),n in agg.items()],columns=['original_file','Day','phase','rows'])
inf.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c1_inference_file_summary.csv',index=False)
print(inf.shape,inf.original_file.nunique()); print(inf.head(10).to_string())
print(inf.phase.value_counts(dropna=False))
print('files with >1 (Day,phase) combo:',(inf.groupby('original_file').size()>1).sum())
