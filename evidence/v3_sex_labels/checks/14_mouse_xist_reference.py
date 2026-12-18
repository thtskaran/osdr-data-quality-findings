"""Step 14: tissue-aware reference for mouse RNA-seq. For each tissue ('material'), the Xist CPM distribution in Y-positive samples
(male-like) and in Y-negative samples with high Xist (female-like). Then for every Y-negative sample: where does its Xist fall?"""
import pandas as pd, numpy as np
A=pd.read_csv('external/verification/v3_sex_labels/all_calls_mapped.csv')
R=pd.read_csv('external/verification/v3_sex_labels/rnaseq_calls_raw.csv')
R=R[R.species=='mus_musculus']
R=R.merge(A[A.datatype=='RNA-seq'][['study','sample','file','isa_sample','source','rec','material','strain']],on=['study','sample','file'],how='left')
R['ypos']=R.ylog>=2.17
R['xcpm']=R.Xist
pd.set_option('display.width',220,'display.max_rows',500)
g=R.groupby('material')
rows=[]
for mat,d in g:
    m=d[d.ypos]; f=d[(~d.ypos)&(d.xlog>=4.28)]
    rows.append((mat,len(m),m.xcpm.quantile([.5,.99]).round(1).tolist() if len(m)>=3 else None,m.xcpm.max().round(1) if len(m) else None,len(f),f.xcpm.quantile([.01,.5]).round(1).tolist() if len(f)>=3 else None,f.xcpm.min().round(1) if len(f) else None))
t=pd.DataFrame(rows,columns=['material','n_Ypos','Xist_CPM_male[median,p99]','male_max','n_Yneg_Xhi','Xist_CPM_female[p1,median]','female_min'])
print(t.to_string())
R.to_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail.csv',index=False)
# Y-negative samples with Xist below 4.28 log2 (~19 CPM)
low=R[(~R.ypos)&(R.xlog<4.28)]
print('\nY-negative with Xist log2CPM<4.28 :',len(low))
print(low[['study','sample','source','rec','material','strain','libsize','Xist','Ddx3y','Eif2s3y','Kdm5d','Uty']].round(2).to_string())
