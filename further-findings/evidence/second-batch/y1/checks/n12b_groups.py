import pandas as pd, numpy as np, csv
d='data/OSD-702/'
cd=pd.read_excel(d+'LSDS-99_Atomic_Force_Microscopy_Master Data Sheet.xlsx',sheet_name='Combined Data',header=None,skiprows=2)
cd=cd.iloc[:,:5]; cd.columns=['trial','animal','group','mic','avgh']
cd['trial']=cd.trial.ffill(); cd['animal']=cd.animal.ffill()
cd=cd[pd.to_numeric(cd.mic,errors='coerce').notna()].copy()
cd['group']=cd.group.ffill()  # group listed on some rows only
tr=pd.read_csv(d+'LSDS-99_Atomic_Force_Microscopy_Master_Data_Sheet_Combined_Data_TRANSFORMED.csv',usecols=[0,1,2])
tr.columns=['sample','mic','avgh']
print('Combined Data rows with micrograph',len(cd),' TRANSFORMED rows',len(tr))
print(cd.head(12).to_string())
# s_ file
s=pd.read_csv(d+'OSD-702_metadata_OSD-702-ISA/s_OSD-702.txt',sep='\t',usecols=['Source Name','Sample Name','Factor Value[Spaceflight]'])
s.columns=['source','sample','isa_group']
m=tr.reset_index(drop=True).copy()
m['mic']=m['mic'].astype(float)
# join by order within animal: sample name -> animal-trial block; match micrograph value order
cd=cd.reset_index(drop=True); cd['mic']=cd.mic.astype(float)
n=min(len(cd),len(m))
cmp=pd.DataFrame({'sample':m['sample'][:n],'mic_tr':m['mic'][:n],'mic_cd':cd['mic'][:n],'animal_cd':cd['animal'][:n],'trial_cd':cd['trial'][:n],'group_cd':cd['group'][:n]})
print('micrograph order agrees for',int((cmp.mic_tr==cmp.mic_cd).sum()),'of',n)
cmp=cmp.merge(s[['sample','isa_group']],on='sample',how='left')
cmp['isa']=cmp.isa_group.map({'Space Flight':'SF','Ground Control':'GC'})
print(cmp.to_string())
cmp.to_csv('second-batch/y1/checks/n12b_table.csv',index=False)
print(pd.crosstab(cmp.group_cd,cmp.isa))
