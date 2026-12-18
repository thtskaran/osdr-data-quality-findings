"""Validation by artificial mixtures. Home sample a (class H, study Sa) mixed with foreign sample b (class F, study Sb) at RNA fraction f:
 counts ~ Poisson(depth_a * ((1-f)*cpm_a + f*cpm_b)/1e6).  Estimation uses references that exclude BOTH studies Sa and Sb.
 f=0 gives the pure-sample (technical noise only) false-positive rate.
Output: sim_mixtures.csv (one row per simulated sample) and a summary of recovery and detection power by fraction."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
rng=np.random.default_rng(20261218)
sm,cpm,genes,sym=load()
mk=pd.read_csv(X+'markers_final.csv')
gi={g:i for i,g in enumerate(genes)}
gidx=[gi[g] for g in mk.ensembl]
M=Model(sm,cpm,gidx)
E=pd.read_csv(X+'estimates_all.csv')
# clean donor pool: samples whose own-estimate foreign fraction is low (<0.05) so donors are not themselves mixtures; depth from manifest
pool=sm.merge(E[['study','sample','foreign']],on=['study','sample'])
pool=pool[pool.foreign<0.05]
homes=['thymus','lung','liver','muscle','soleus','spleen','heart','kidney','cerebellum','hippocampus','colon']
fam_cls={'thymus':'thymus','heart':'heart','liver':'liver','muscle':'muscle','brain':'cerebrum','kidney':'kidney','colon':'colon','lung':'lung','spleen':'spleen'}
fr=[0,0.005,0.01,0.02,0.03,0.05,0.10,0.20,0.50]
NP=25
rows=[]
cache={}
for H in homes:
    ha=pool[pool.cls==H]
    for k in range(NP):
        a=ha.iloc[rng.integers(len(ha))]
        for F,fc in fam_cls.items():
            if F==fam(H): continue
            fb=pool[(pool.cls==fc)&(pool.study!=a.study)]
            if len(fb)==0: continue
            b=fb.iloc[rng.integers(len(fb))]
            ia=sm.index[(sm.study==a.study)&(sm['sample']==a['sample'])][0]
            ib=sm.index[(sm.study==b.study)&(sm['sample']==b['sample'])][0]
            ca=np.asarray(cpm[ia]); cb=np.asarray(cpm[ib])
            depth=a.total_counts
            key=(H,a.study,b.study)
            if key not in cache: cache[key]=M.design(H,exclude=(a.study,b.study))
            for f in fr:
                mix=((1-f)*ca+f*cb)
                cnt=rng.poisson(depth*mix/1e6)
                y=(cnt/max(cnt.sum(),1)*1e6)[gidx]
                names,Rm=cache[key]
                bb=wnnls(y,Rm)
                fo,d=fractions(names,bb,H)
                rows.append(dict(home=H,foreign_cls=F,f_true=f,f_hat_F=d.get(F,0.0),f_hat_foreign_total=fo,f_hat_home=d.get(fam(H),0.0),a=a['sample'],b=b['sample']))
S=pd.DataFrame(rows); S.to_csv(X+'sim_mixtures.csv',index=False)
g=S.groupby('f_true')
print('Recovery of the foreign tissue fraction (all pairs):')
print(g.f_hat_F.describe(percentiles=[.05,.5,.95]).round(4).to_string())
# detection rule examples: f_hat_F >= t
print('\nDetection rate (fraction of simulated mixtures with f_hat_F >= t), by true fraction')
tab={}
for t in [0.01,0.02,0.03,0.05,0.10]:
    tab[t]=S.groupby('f_true').apply(lambda x:(x.f_hat_F>=t).mean(),include_groups=False)
print(pd.DataFrame(tab).round(3).to_string())
print('\nBy foreign tissue at f_true=0.02 and 0.05: mean f_hat_F, detection at t=0.03')
for ft in [0.02,0.05]:
    x=S[S.f_true==ft].groupby('foreign_cls').agg(mean_hat=('f_hat_F','mean'),det=('f_hat_F',lambda v:(v>=0.03).mean()))
    print(ft);print(x.round(3).to_string())
print('\nBy home tissue at f_true=0 (pure): fraction with ANY foreign tissue >=0.03 / >=0.05 (from f_hat_foreign_total)')
z=S[S.f_true==0].groupby('home').agg(n=('f_hat_foreign_total','size'),ge03=('f_hat_foreign_total',lambda v:(v>=0.03).mean()),ge05=('f_hat_foreign_total',lambda v:(v>=0.05).mean()),mean=('f_hat_foreign_total','mean'))
print(z.round(3).to_string())
