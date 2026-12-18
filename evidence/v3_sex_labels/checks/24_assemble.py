"""Step 24: assemble the final per-sample table sex_calls.csv (RNA-seq + GeneLab arrays + GEO-derived arrays) with a conservative status.
Array calls from platforms whose Y probes could not be validated use the Xist axis only (weak)."""
import pandas as pd, numpy as np, re
A=pd.read_csv('external/verification/v3_sex_labels/all_calls_mapped.csv')
A['platform_note']=''
# arrays: parse Ymethod; unvalidated => Xist only
isarr=A.datatype=='microarray'
ym=A.marker_values.str.extract(r'Ymethod=(\w+)')[0]; xr=A.marker_values.str.extract(r'Xist_rank=([\d\.nan]+)')[0].astype(float)
A.loc[isarr,'platform_note']=ym[isarr]
unv=isarr&(ym!='validated')
def xonly(x):
    if np.isnan(x): return 'no_probes'
    return 'female?' if x>=0.85 else ('male?' if x<=0.55 else 'ambiguous')
A.loc[unv,'called']=[xonly(x) for x in xr[unv]]
# GEO arrays
G=pd.read_csv('external/verification/v3_sex_labels/array_calls_geo.csv')
G=G[G.study.notna()].copy()
G['sample']=G.gsm; G['datatype']='microarray(GEO series matrix)'; G['file']=G.gse
G['marker_values']=G.apply(lambda r:f'Xist_rank={r.xr:.2f}; Y_rank={r.yr:.2f}; Y_thr={r.ythr:.2f}; Ymethod={r.yflag}',axis=1)
G['platform_note']=G.yflag.fillna('no_Y_probes')
G['rec_src']=np.where(G.factor_sex.fillna('')!='','factor',np.where(G.sex_raw.fillna('').str.lower().isin(['male','female']),'characteristic','none'))
unvg=G.platform_note!='validated'
G.loc[unvg,'called']=[xonly(x) if pd.notna(x) else 'no_probes' for x in G.loc[unvg,'xr']]
G['isa_sample']=G.isa_sample
cols=['study','sample','isa_sample','source','datatype','rec','rec_src','called','marker_values','platform_note','material','file']
S=pd.concat([A[cols],G[cols]],ignore_index=True)
def status(r):
    rec=r.rec; called=r.called if isinstance(r.called,str) else 'no_probes'
    weak=called.endswith('?'); c=called.replace('?','')
    if rec in('male','female'):
        if weak: return 'weak_agree' if c==rec else ('weak_DISAGREE' if c in('male','female') else 'undeterminable')
        if c==rec: return 'agree'
        if c in('male','female'): return 'DISAGREE'
        if c in('mixed','no_signal'): return 'atypical_pattern'
        return 'undeterminable'
    return 'no_record'
S['status']=S.apply(status,axis=1)
S=S.rename(columns={'rec':'recorded_sex','called':'called_sex'})
S=S.drop_duplicates(['study','sample','datatype','file'])
S.to_csv('research_notes/NASA record verification/v3_sex_labels/sex_calls.csv',index=False)
R=S[S.recorded_sex.isin(['male','female'])]
print('samples in table',len(S),'studies',S.study.nunique())
print('with recorded sex:',len(R),'in',R.study.nunique(),'studies'); print(R.status.value_counts())
t=R.groupby('study').status.value_counts().unstack(fill_value=0)
for c in ['agree','weak_agree','DISAGREE','weak_DISAGREE','atypical_pattern','undeterminable']:
    if c not in t: t[c]=0
t['datatypes']=R.groupby('study').datatype.agg(lambda x:'/'.join(sorted(set(x)))); t['recorded_in']=R.groupby('study').rec_src.agg(lambda x:'/'.join(sorted(set(x))))
t.to_csv('research_notes/NASA record verification/v3_sex_labels/scan_by_study.csv')
print(t.to_string())
print('\nstudies with DISAGREE:',sorted(t[t.DISAGREE>0].index,key=lambda s:int(s[4:])))
print('studies with weak_DISAGREE:',sorted(t[t.weak_DISAGREE>0].index,key=lambda s:int(s[4:])))
print('studies atypical:',sorted(t[t.atypical_pattern>0].index,key=lambda s:int(s[4:])))
x=S[S.status.isin(['DISAGREE','weak_DISAGREE','atypical_pattern'])]
print(x[['study','sample','source','recorded_sex','rec_src','called_sex','datatype','material']].to_string())
