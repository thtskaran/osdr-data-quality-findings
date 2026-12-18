"""Step 9: calls for GeneLab microarray tables from percentile-rank scores. Thresholds = midpoints of the empty gap between the
two modes of the pooled score histograms (08_array_explore.out), with a 'mid' band around them."""
import pandas as pd, numpy as np
w=pd.read_csv('external/verification/v3_sex_labels/array_wide.csv')
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
isa['rec']=isa.sex_raw.fillna('').str.lower().replace({'':'none','not applicable':'NA','not available':'NA'})
T={'Mus musculus':dict(y=(0.18,0.30),x=(0.55,0.80)),'Homo sapiens':dict(y=(0.33,0.42),x=(0.55,0.85)),'Rattus norvegicus':dict(y=(0.10,0.20),x=(0.55,0.85))}
def lvl(v,t):
    if np.isnan(v): return 'NA'
    return 'lo' if v<=t[0] else ('hi' if v>=t[1] else 'mid')
w['ypos']=[lvl(v,T[o]['y']) for v,o in zip(w.yscore,w.org)]
w['xpos']=[lvl(v,T[o]['x']) for v,o in zip(w.xscore,w.org)]
def call(r):
    y,x=r.ypos,r.xpos
    if y=='NA' and x=='NA': return 'no_probes'
    if y=='hi' and x in('lo','NA'): return 'male'
    if y=='lo' and x in('hi',): return 'female'
    if y=='hi' and x=='hi': return 'mixed'
    if y=='lo' and x=='lo': return 'no_signal'
    if y=='lo' and x=='NA': return 'female?'
    if y=='NA' and x=='hi': return 'female?'
    if y=='NA' and x=='lo': return 'male?'
    return 'ambiguous'
w['called']=w.apply(call,axis=1)
m=w.merge(isa[['study','sample','source','rec','material']],on=['study','sample'],how='left')
print('unmatched:',m[m.rec.isna()].groupby('study').size().to_dict())
m['rec']=m.rec.fillna('unmatched')
m.to_csv('external/verification/v3_sex_labels/array_calls_merged.csv',index=False)
for s,g in m.groupby('study',sort=False):
    c=g.groupby(['rec','called']).size()
    print(s,g.org.iat[0][:3],' '.join(f'{a}>{b}:{n}' for (a,b),n in c.items()))
