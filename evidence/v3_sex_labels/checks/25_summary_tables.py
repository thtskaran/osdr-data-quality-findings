"""Step 25: tables for claims V3-A, V3-B, V3-E from sex_calls.csv + detail tables."""
import pandas as pd, numpy as np
pd.set_option('display.width',250,'display.max_rows',500,'display.max_colwidth',80)
S=pd.read_csv('research_notes/NASA record verification/v3_sex_labels/sex_calls.csv')
# override: OSD-972 chip Xist probe not informative
S.loc[(S.study=='OSD-972')&(S.status=='weak_DISAGREE'),'status']='undeterminable'
S.to_csv('research_notes/NASA record verification/v3_sex_labels/sex_calls.csv',index=False)
S['rec_or_none']=S.recorded_sex.fillna('none')
print('=== V3-A: studies with recorded sex (characteristic or factor) and a usable expression table:')
R=S[S.recorded_sex.isin(['male','female'])]
by=R.groupby('study').status.value_counts().unstack(fill_value=0)
print('studies:',len(by),'samples:',len(R)); print(R.status.value_counts().to_string())
dis=by[(by.get('DISAGREE',0)>0)]
print('studies with >=1 definite disagreement:',list(dis.index))
print(dis[[c for c in dis.columns]].to_string())
# strict: studies where a definite call exists for >= half the samples
print('\n=== V3-E candidate studies: no Characteristics[Sex]; sex only as Factor Value or absent; both sexes called')
nr=S[(S.rec_src!='characteristic')]
g=nr.groupby('study').called_sex.value_counts().unstack(fill_value=0)
g['recorded_in']=nr.groupby('study').rec_src.agg(lambda x:'/'.join(sorted(set(x.fillna('none')))))
g['n_rec_factor_M']=nr[nr.recorded_sex=='male'].groupby('study').size(); g['n_rec_factor_F']=nr[nr.recorded_sex=='female'].groupby('study').size()
cols=[c for c in g.columns if c not in('recorded_in',)]
g['both_sexes_called']=(g.get('male',0)>0)&(g.get('female',0)>0)
print(g[g.both_sexes_called].fillna(0).to_string())
print('\nstatus of those with factor-recorded sex:')
print(nr[nr.rec_src=='factor'].groupby('study').status.value_counts().unstack(fill_value=0).to_string())
