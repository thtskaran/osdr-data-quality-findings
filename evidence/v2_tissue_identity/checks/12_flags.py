"""Apply the flag rule to every sample, with gene-bootstrap confidence intervals for the flagged ones.
Rule (set from the artificial-mixture validation, script 07, and from the distribution of ordinary samples, see summary):
  foreign tissue F (any marker tissue except the home family and except blood) is 'present' in a sample when
     f_F >= bar(home,F) (0.10; 0.20 for lymphoid sets in lymphocyte-bearing tissues; 0.15 for adipose)   AND   (f_F - median f_F of the sample's own study/tissue) >= 5 robust SD  (SD = 1.4826*MAD, floored at 0.02)
  'wrong tissue' when the home-family fraction is < 0.20.
Output: all_flags.csv, near_miss.csv, flags_summary.txt"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
rng=np.random.default_rng(7)
sm,cpm,genes,sym=load()
E=pd.read_csv(X+'estimates_all.csv')
SX=pd.read_csv(X+'sexgenes_all.csv')
E=E.merge(sm[['study','sample','sex','strain','material','group','nuisance_frac']],on=['study','sample'])
E=E.merge(SX[['study','sample','Xist','Y_sum']],on=['study','sample'])
fcols=['f_'+t for t in MARKER_TISSUES]
E['home_fam']=E.cls.map(fam)
# per sample foreign-family fractions excluding home and blood
for t in MARKER_TISSUES:
    E['x_'+t]=np.where(E.home_fam==t,0.0,E['f_'+t])
xt=[t for t in MARKER_TISSUES if t!='blood']
E['foreign_nb']=E[['x_'+t for t in xt]].sum(axis=1)
grp=['study','cls']
FLAG=[]; DEV={}
for t in xt:
    med=E.groupby(grp)['x_'+t].transform('median')
    mad=E.groupby(grp)['x_'+t].transform(lambda v:(v-v.median()).abs().median())
    sd=np.maximum(1.4826*mad,0.02)
    E['z_'+t]=(E['x_'+t]-med)/sd
    E['dev_'+t]=E['x_'+t]-med
E['home_med']=E.groupby(grp)['f_home'].transform('median')
hit=np.zeros((len(E),len(xt)),bool)
for k,t in enumerate(xt): hit[:,k]=(E['x_'+t]>=np.array([bar(h,t) for h in E.home_fam]))&(E['z_'+t]>=5)
E['n_foreign_hits']=hit.sum(axis=1)
E['foreign_hits']=[ '+'.join(t for t,h in zip(xt,row) if h) for row in hit]
E['wrong_tissue']=(E.f_home<0.20)&(E.home_med>=0.20)
E['study_model_quality']=np.where(E.groupby(grp).foreign_nb.transform('median')>0.30,'low (home profile poorly modelled)','ok')
E['flag']=(E.n_foreign_hits>0)|E.wrong_tissue
def grade(r):
    if r.wrong_tissue: return 'A: wrong tissue (home <20%)'
    deficit=r.home_med-r.f_home
    return 'B: major admixture (home fraction >=30 points below study median)' if deficit>=0.30 else 'C: moderate admixture (10-30 points)'
E['grade']=[grade(r) if r.flag else '' for _,r in E.iterrows()]
# bootstrap CI over marker genes for flagged samples
mk=pd.read_csv(X+'markers_final.csv')
gi={g:i for i,g in enumerate(genes)}
gidx=np.array([gi[g] for g in mk.ensembl])
M=Model(sm,cpm,gidx)
Y=np.asarray(cpm[:,gidx])
smi=sm.set_index(['study','sample']).index
fl=E[E.flag]
ci_rows=[]
for _,r in fl.iterrows():
    i=sm.index[(sm.study==r.study)&(sm['sample']==r['sample'])][0]
    names,Rm=M.design(r.cls,exclude=(r.study,))
    B=[]
    for b in range(300):
        s=rng.integers(0,len(gidx),len(gidx))
        bb=wnnls(Y[i][s],Rm[s])
        fo,d=fractions(names,bb,r.cls)
        B.append([d.get(t,0.0) for t in MARKER_TISSUES]+[d.get(r.home_fam,0.0)])
    B=np.array(B)
    row={'study':r.study,'sample':r['sample']}
    for k,t in enumerate(MARKER_TISSUES): row['lo_'+t]=np.percentile(B[:,k],2.5); row['hi_'+t]=np.percentile(B[:,k],97.5)
    row['lo_home']=np.percentile(B[:,-1],2.5); row['hi_home']=np.percentile(B[:,-1],97.5)
    ci_rows.append(row)
CI=pd.DataFrame(ci_rows)
out=E[E.flag].merge(CI,on=['study','sample'])
# genetic sex call
def sexcall(r):
    x,y=r.Xist,r.Y_sum
    if x>10 and y>10: return 'mixed (Xist and Y genes)'
    if x>y*3 and x>10: return 'female-type'
    if y>x*3 and y>10: return 'male-type'
    return 'unclear'
out['genetic_sex']=out.apply(sexcall,axis=1)
keep=['study','sample','cls','grade','flag','foreign_hits','f_home','lo_home','hi_home']+['f_'+t for t in MARKER_TISSUES]+['lo_'+t for t in MARKER_TISSUES]+['hi_'+t for t in MARKER_TISSUES]+['home_med','foreign_nb','r_log','sex','genetic_sex','Xist','Y_sum','strain','study_model_quality','nuisance_frac']
out=out.sort_values(['grade','study','sample'])
out[keep].round(4).to_csv(X+'all_flags_raw.csv',index=False)
# near misses
nm=E[(~E.flag)&(((E[['x_'+t for t in xt]].max(axis=1)>=0.05)&(E[['z_'+t for t in xt]].max(axis=1)>=5)))]
nm[['study','sample','cls','f_home','foreign_nb']+['x_'+t for t in xt]].round(3).to_csv(X+'near_miss.csv',index=False)
E.to_csv(X+'estimates_all_annotated.csv',index=False)
print('samples',len(E),'flagged',int(E.flag.sum()),'near misses',len(nm))
print(out.groupby(['grade']).size())
print(out.groupby(['study','cls']).size().to_string())
