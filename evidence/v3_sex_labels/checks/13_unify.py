"""Step 13: unify RNA-seq and microarray calls into sex_calls_all.csv with robust sample-name mapping to the ISA sample table."""
import pandas as pd, numpy as np, glob, re, os
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples_v2.csv')
# recorded sex = Characteristics[Sex] if present else Factor Value[Sex]; keep where it came from
isa['rec']=isa.rec2.fillna('').replace({'':'none'})
isa['rec_src']=np.where(isa.char_sex.fillna('')!='','characteristic',np.where(isa.fac_sex.fillna('')!='','factor','none'))
isa['raw_flag']=isa.sex_raw.fillna('').str.lower()
def norm(x): return re.sub(r'[^a-z0-9]','',str(x).lower())
isamap={}
for s,g in isa.groupby('study'):
    isamap[s]={'exact':dict(zip(g['sample'],g.index)),'norm':{}}
    for i,smp in zip(g.index,g['sample']): isamap[s]['norm'].setdefault(norm(smp),i)
rsmap={}
for s in isa.study.unique():
    d={}
    for f in glob.glob(f'data/{s}/*runsheet*.csv'):
        try: r=pd.read_csv(f)
        except Exception: continue
        if 'Sample Name' in r and 'Original Sample Name' in r:
            for a,b in zip(r['Sample Name'],r['Original Sample Name']): d[a]=b
    rsmap[s]=d
def find(study,name):
    m=isamap.get(study)
    if m is None: return None
    if name in m['exact']: return m['exact'][name]
    o=rsmap.get(study,{}).get(name)
    if o is not None:
        if o in m['exact']: return m['exact'][o]
        if norm(o) in m['norm']: return m['norm'][norm(o)]
    n2=re.sub(r'_(UPX|mRNA|totRNA)$','',name)
    for cand in (n2,n2.replace('_Cyanine-3_sample',' Cyanine-3 sample'),n2.replace('GLDS-815_rna-seq_','')):
        if cand in m['exact']: return m['exact'][cand]
        if norm(cand) in m['norm']: return m['norm'][norm(cand)]
    return None
rna=pd.read_csv('external/verification/v3_sex_labels/rnaseq_calls_raw.csv')
rna['datatype']='RNA-seq'
rna['marker_values']=rna.apply(lambda r:'; '.join(f'{k}={r[k]:.2f}' for k in ['Xist','XIST','Ddx3y','Eif2s3y','Kdm5d','Uty','DDX3Y','KDM5D','UTY','RPS4Y1','EIF1AY','ZFY'] if k in r and pd.notna(r[k]))+f'; libsize={r.libsize:.0f}; log2cpm_Y={r.ylog:.2f}; log2cpm_Xist={r.xlog:.2f}',axis=1)
arr=pd.read_csv('external/verification/v3_sex_labels/array_calls_final.csv')
arr['datatype']='microarray'
arr['marker_values']=arr.apply(lambda r:f'Xist_rank={r.xr:.2f}; Y_rank={r.yr:.2f}; Y_thr={r.ythr:.2f}; Ymethod={r.yflag}',axis=1)
cols=['study','sample','datatype','called','marker_values']
A=pd.concat([rna[cols+['file']].rename(columns={'file':'file'}),arr[cols]],ignore_index=True)
A['isa_idx']=[find(s,n) for s,n in zip(A.study,A['sample'])]
A=A.join(isa[['sample','source','rec','rec_src','raw_flag','organism','material','strain']].rename(columns={'sample':'isa_sample'}),on='isa_idx')
A['rec']=A.rec.fillna('unmatched')
print('unmatched after mapping:',A[A.rec=='unmatched'].groupby('study').size().to_dict())
A.to_csv('external/verification/v3_sex_labels/all_calls_mapped.csv',index=False)
print(A.datatype.value_counts(), A.study.nunique())
