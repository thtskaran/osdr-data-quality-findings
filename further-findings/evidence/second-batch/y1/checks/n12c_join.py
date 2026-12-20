import pandas as pd, numpy as np
d='data/OSD-702/'
cd=pd.read_excel(d+'LSDS-99_Atomic_Force_Microscopy_Master Data Sheet.xlsx',sheet_name='Combined Data',header=None,skiprows=2)
cd=cd.iloc[:,:5]; cd.columns=['trial','animal','group','mic','avgh']
cd['trial']=cd.trial.ffill(); cd['animal']=cd.animal.ffill()
cd=cd[pd.to_numeric(cd.mic,errors='coerce').notna()].copy()
cd['group']=cd.group.ffill()
cd['mic']=cd.mic.astype(float).round(3); cd['avgh']=pd.to_numeric(cd.avgh,errors='coerce').round(2)
tr=pd.read_csv(d+'LSDS-99_Atomic_Force_Microscopy_Master_Data_Sheet_Combined_Data_TRANSFORMED.csv',usecols=[0,1,2]); tr.columns=['sample','mic','avgh']
tr['mic']=tr.mic.astype(float).round(3); tr['avgh']=pd.to_numeric(tr.avgh,errors='coerce').round(2)
m=tr.merge(cd,on=['mic','avgh'],how='left',suffixes=('','_cd'))
print('rows',len(tr),'matched',m.animal.notna().sum(),'duplicated matches',m.duplicated('sample').sum())
s=pd.read_csv(d+'OSD-702_metadata_OSD-702-ISA/s_OSD-702.txt',sep='\t',usecols=['Source Name','Sample Name','Factor Value[Spaceflight]']); s.columns=['source','sample','isa']
m=m.merge(s,on='sample'); m['isa']=m.isa.map({'Space Flight':'SF','Ground Control':'GC'})
m['animal_name_in_sample']=m['sample'].str[:3]
m['lab_animal']=m.animal.str[:3]
print(m[['sample','mic','group','animal','trial','isa']].to_string())
print(pd.crosstab(m.group,m.isa))
print('sample-name animal == lab Combined-Data animal:',(m.animal_name_in_sample==m.lab_animal).sum(),'of',len(m))
m.to_csv('second-batch/y1/checks/n12c_table.csv',index=False)
