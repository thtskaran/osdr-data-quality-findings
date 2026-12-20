import pandas as pd, glob
D='data/'
s=pd.read_csv(D+'OSD-771/OSD-771_metadata_OSD-771-ISA/s_OSD-771.txt',sep='\t')
print(s.shape)
age=[c for c in s.columns if 'Factor Value[Age]' in c][0]; eu=[c for c in s.columns if 'Age at Euthanasia' in c][0]
s['old']=s['Sample Name'].str.contains('_OLD_'); s['yng']=s['Sample Name'].str.contains('_YNG_')
print(s.old.sum(),s.yng.sum())
print(pd.crosstab(s['Sample Name'].str.extract(r'_(OLD|YNG)_')[0],s[age]))
print(pd.crosstab(s['Sample Name'].str.extract(r'_(OLD|YNG)_')[0],s[eu]))
bad=s[((s.old)&(s[age]==12))|((s.yng)&(s[age]==29))]
print('bad rows',len(bad),'old&12',int((bad.old).sum()),'yng&29',int(bad.yng.sum()))
print(bad[['Sample Name',age,eu]].to_string())
print('Euth age on old&12:',bad[bad.old][eu].unique(),' yng&29:',bad[bad.yng][eu].unique())
# condition groups in processed
st=pd.read_csv(D+'OSD-771/GLDS-674_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0); print(st.shape); print(st.condition.value_counts().to_string())
