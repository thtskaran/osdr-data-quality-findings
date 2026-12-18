"""Step 22: scan tables from all_calls_mapped.csv (recorded sex = characteristic or factor): per study counts and the disagreement /
atypical lists; V3-E table for studies whose sex is recorded only as a Factor Value or not at all."""
import pandas as pd, numpy as np
pd.set_option('display.width',250,'display.max_rows',800,'display.max_colwidth',60)
A=pd.read_csv('external/verification/v3_sex_labels/all_calls_mapped.csv')
# one row per (study, isa_sample, datatype): drop duplicate-file rows by keeping first file per sample name
A=A.sort_values(['study','sample','file'],na_position='last')
def status(r):
    rec=r.rec; weak=isinstance(r.called,str) and r.called.endswith('?'); c=r.called.replace('?','') if isinstance(r.called,str) else r.called
    if rec in('male','female'):
        if weak: return 'weak_agree(single axis)' if c==rec else 'undeterminable'
        if c==rec: return 'agree'
        if c in('male','female'): return 'DISAGREE'
        if c in('mixed','no_signal'): return 'atypical_pattern'
        return 'undeterminable'
    return 'no_record'
A['status']=A.apply(status,axis=1)
A.to_csv('external/verification/v3_sex_labels/scan_status.csv',index=False)
rec=A[A.rec.isin(['male','female'])]
t=rec.groupby('study').status.value_counts().unstack(fill_value=0)
t['recorded_src']=rec.groupby('study').rec_src.agg(lambda x:'/'.join(sorted(set(x))))
t['n']=t[['agree','DISAGREE','atypical_pattern','undeterminable']].sum(axis=1)
print('recorded-sex studies scanned:',len(t)); print(t.sum(numeric_only=True))
print('studies with any DISAGREE:',t[t.DISAGREE>0].index.tolist())
print('studies with atypical:',t[t.atypical_pattern>0].index.tolist())
print('studies with undeterminable:',t[t.undeterminable>0].index.tolist())
t.to_csv('external/verification/v3_sex_labels/scan_by_study_recorded.csv')
print(t.to_string())
nr=A[~A.rec.isin(['male','female'])]
print('\nNO recorded sex (neither characteristic nor factor): studies',nr.study.nunique())
u=nr.groupby('study').called.value_counts().unstack(fill_value=0); print(u.to_string())
# factor-recorded studies
fa=A[A.rec_src=='factor']
print('\nfactor-recorded studies, agreement:'); print(fa.groupby('study').status.value_counts().unstack(fill_value=0).to_string())
print('\nDISAGREE / atypical rows:')
x=A[A.status.isin(['DISAGREE','atypical_pattern'])]
print(x[['study','sample','source','rec','rec_src','called','material','datatype']].to_string())
