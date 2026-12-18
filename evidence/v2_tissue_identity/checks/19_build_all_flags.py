"""Assemble all_flags.csv: every sample over the bar, with fractions (point estimate and 95% gene-bootstrap interval), evidence and tier."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd, re
from tilib import *
X='<project>/external/verification/v2_tissue_identity/'
OUT='<project>/research_notes/NASA record verification/v2_tissue_identity/'
F=pd.read_csv(X+'all_flags_raw.csv')
E=pd.read_csv(X+'estimates_all_annotated.csv')
N=pd.read_csv(X+'nearest_all.csv')[['study','sample','best1','cor1','cor_home']]
F=F.merge(N,on=['study','sample'],how='left')
T=['thymus','heart','liver','muscle','brain','kidney','colon','lung','spleen','adipose','blood']
core=set(['liver','kidney','heart','muscle','soleus','lung','thymus','spleen','brain','cerebellum','hippocampus','cerebrum','colon','cecum'])
claimed={('OSD-576','RR23_R-TA_VIV_V1'):'V2-A',('OSD-248','Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4'):'V2-C',('OSD-273','Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83'):'V2-D',('OSD-379','RR8_LVR_GC_LAR_YNG_GL5'):'V2-D',
 ('OSD-515','RR23_TMS_FLT_F7'):'V2-E',('OSD-515','RR23_TMS_FLT_F8'):'V2-E',('OSD-515','RR23_TMS_FLT_F9'):'V2-E',('OSD-949','GSM7711936'):'V2-E'}
for s in ['BSL_LAR_Rep4_B4','FLT_LAR_Rep3_F4','FLT_LAR_Rep7_F8','BSL_ISS-T_Rep2_B2','FLT_ISS-T_Rep8_F8']: claimed[('OSD-244','Mmus_C57-6T_TMS_'+s)]='V2-B (named five)'
def key(study,s):
    if study in ('OSD-244','OSD-248','OSD-243','OSD-245','OSD-246','OSD-247'):
        m=re.match(r'Mmus_C57-6T_[A-Z]+_(.*)',s); return ('RR6',m.group(1)) if m else None
    if study in ('OSD-272','OSD-273','OSD-274'):
        m=re.match(r'Mmus_C57-6J_[A-Z]+_(.*)',s); return ('Cryo',m.group(1)) if m else None
    if study in ('OSD-379','OSD-511'):
        m=re.search(r'_(GC|FLT|VIV|BSL)_(LAR|ISS-T)_(YNG|OLD)_([A-Z]+\d+)$',s); return ('RR8','_'.join(m.groups())) if m else None
    if study in ('OSD-563','OSD-564','OSD-612','OSD-667','OSD-899','OSD-900'):
        m=re.search(r'RR10_[A-Za-z]+_(FLT|GC|VIV|BSL)_(WT|KO)_([FGVB]\d+)',s); return ('RR10','_'.join(m.groups())) if m else None
    if study in ('OSD-463','OSD-464','OSD-506','OSD-512','OSD-513','OSD-515','OSD-525','OSD-576','OSD-665','OSD-666','OSD-770'):
        m=re.search(r'RR23_[A-Za-z-]+_(FLT|GC|VIV)_([FGV]\d+)',s); return ('RR23',m.group(1)+'_'+m.group(2)) if m else None
    return None
E['akey']=[key(a,b) for a,b in zip(E.study,E['sample'])]
Ek=E[E.akey.notna()]
def siblings(r):
    k=key(r.study,r['sample'])
    if k is None: return ''
    o=Ek[(Ek.akey==k)&(Ek.study!=r.study)]
    if len(o)==0: return 'no other tissue of this animal on disk'
    bad=o[o.flag]
    return '%d other tissue samples of the same animal on disk; %d flagged (%s)'%(len(o),len(bad),'; '.join(sorted(set(b.study+':'+b.cls for _,b in bad.iterrows()))) if len(bad) else 'none')
F['same_animal']=[siblings(r) for _,r in F.merge(E[['study','sample','akey']],on=['study','sample']).iterrows()]
def comp(r,thr=0.05):
    parts=[]
    for t in T:
        v=r['f_'+t]
        if v>=thr: parts.append('%s %.2f (%.2f-%.2f)'%(t,v,r['lo_'+t],r['hi_'+t]))
    return '; '.join(sorted(parts,key=lambda x:-float(x.split()[1])))
F['composition']=F.apply(comp,axis=1)
F['home_fraction_CI']=F.apply(lambda r:'%.2f (%.2f-%.2f)'%(r.f_home,r.lo_home,r.hi_home),axis=1)
def category(r):
    if r.grade.startswith('A'):
        top=max(T,key=lambda t:r['f_'+t])
        if r['f_'+top]>=0.8 and top!=fam(r.cls): return 'wrong tissue, single other tissue (label swap or duplicate library?)'
        return 'wrong tissue, mixed composition (dissection of the wrong region / adjacent tissues, not a clean swap)'
    return 'admixture of other tissue(s) at dissection'
F['category']=F.apply(category,axis=1)
lymph=F.foreign_hits.fillna('').apply(lambda s:set(s.split('+'))<= {'thymus','spleen',''})
F['tier']=np.where(F.cls.isin(core)&~(lymph&~F.grade.str.startswith('A')),'1: core tissue, outside ordinary variation','2: indicative (home tissue not modelled by marker set, or lymphoid-only signal)')
F['hi_foreign_lower_bound']=[max([r['lo_'+t] for t in T if t!=fam(r.cls) and t!='blood' and (t in str(r.foreign_hits).split('+'))] or [0]) for _,r in F.iterrows()]
F['claim_id']=[claimed.get((a,b),'NEW') for a,b in zip(F.study,F['sample'])]
F.loc[(F.study=='OSD-244')&(F.claim_id=='NEW'),'claim_id']='NEW (V2-B "further ten weaker" may overlap)'
F['recorded_sex']=F.sex
def action(r):
    if r.grade.startswith('A'): return 'flag sample as not the labelled tissue; exclude from differential-expression tables and from tissue-level analyses; keep raw data with a note'
    if r.tier.startswith('1'): return 'flag as contaminated with other tissue (see composition); exclude from DE or carry a covariate; note in record'
    return 'note only / review'
F['recommended_action']=F.apply(action,axis=1)
cols=['study','sample','cls','claim_id','tier','grade','category','home_fraction_CI','composition','foreign_hits','nearest class (secondary method)','recorded_sex','genetic_sex','Xist','Y_sum','same_animal','study_model_quality','r_log','recommended_action']
F=F.rename(columns={'cls':'labelled_tissue_class'})
F['nearest class (secondary method)']=F.best1.fillna('')+' (r=%s)'%'' 
F['nearest class (secondary method)']=[('%s (r=%.2f; home class r=%.2f)'%(a,b,c)) if isinstance(a,str) else '' for a,b,c in zip(F.best1,F.cor1,F.cor_home)]
cols[2]='labelled_tissue_class'
out=F[cols].sort_values(['tier','grade','study','sample'])
out.to_csv(OUT+'all_flags.csv',index=False)
# wide numeric version
wide=F[['study','sample','labelled_tissue_class','claim_id','tier','grade']+['f_home','lo_home','hi_home']+['f_'+t for t in T]+['lo_'+t for t in T]+['hi_'+t for t in T]].round(3)
wide.to_csv(OUT+'all_flags_numeric.csv',index=False)
print(len(out),'flagged;',out.tier.value_counts().to_dict())
print(out.groupby(['tier','grade']).size())
print(out.groupby('claim_id').size())
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
t1=out[out.tier.str.startswith('1')]
print(t1[['study','sample','claim_id','grade','home_fraction_CI','composition']].to_string())
