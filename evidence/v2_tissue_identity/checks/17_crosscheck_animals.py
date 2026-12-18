"""Same-animal cross-check for each claimed sample: find the samples of the same animal in the mission's other tissue studies
(matching the sample-name suffix after the tissue token) and show their identity estimates."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd, re
X='<project>/external/verification/v2_tissue_identity/'
E=pd.read_csv(X+'estimates_all_annotated.csv')
SX=pd.read_csv(X+'sexgenes_all.csv')[['study','sample','Xist','Y_sum']]
E=E.merge(SX,on=['study','sample'],suffixes=('','_sx'))
def key(study,sample):
    s=sample
    if study in ('OSD-244','OSD-248','OSD-243','OSD-245','OSD-246','OSD-247'):
        m=re.match(r'Mmus_C57-6T_[A-Z]+_(.*)',s); return m.group(1) if m else None
    if study in ('OSD-272','OSD-273','OSD-274'):
        m=re.match(r'Mmus_C57-6J_[A-Z]+_(.*)',s); return m.group(1) if m else None
    if study=='OSD-379' or study=='OSD-511':
        m=re.search(r'_(GC|FLT|VIV|BSL)_(LAR|ISS-T)_(YNG|OLD)_([A-Z]+\d+)$',s); return '_'.join(m.groups()) if m else None
    if study in ('OSD-563','OSD-564','OSD-612','OSD-667','OSD-899','OSD-900'):
        m=re.search(r'RR10_[A-Za-z]+_(FLT|GC|VIV|BSL)_(WT|KO)_([FGVB]\d+)',s); return '_'.join(m.groups()) if m else None
    if study.startswith('OSD-5') or study in ('OSD-463','OSD-464','OSD-665','OSD-666','OSD-770'):
        m=re.search(r'RR23_[A-Za-z-]+_(FLT|GC|VIV)_([FGV]\d+)',s); return m.group(1)+'_'+m.group(2) if m else None
    return None
E['key']=[key(a,b) for a,b in zip(E.study,E['sample'])]
def mission(study):
    if study in ('OSD-243','OSD-244','OSD-245','OSD-246','OSD-247','OSD-248'): return 'RR6'
    if study in ('OSD-272','OSD-273','OSD-274'): return 'RRRM?/RR-Cryo'
    if study in ('OSD-379','OSD-511'): return 'RR8'
    if study in ('OSD-463','OSD-464','OSD-506','OSD-512','OSD-513','OSD-515','OSD-525','OSD-576','OSD-665','OSD-666','OSD-770'): return 'RR23'
    if study in ('OSD-563','OSD-564','OSD-612','OSD-667','OSD-899','OSD-900'): return 'RR10'
    return None
E['mission']=[mission(s) for s in E.study]
claimed=[('V2-A','OSD-576','RR23_R-TA_VIV_V1'),
 ('V2-B','OSD-244','Mmus_C57-6T_TMS_BSL_LAR_Rep4_B4'),('V2-B','OSD-244','Mmus_C57-6T_TMS_FLT_LAR_Rep3_F4'),('V2-B','OSD-244','Mmus_C57-6T_TMS_FLT_LAR_Rep7_F8'),('V2-B','OSD-244','Mmus_C57-6T_TMS_BSL_ISS-T_Rep2_B2'),('V2-B','OSD-244','Mmus_C57-6T_TMS_FLT_ISS-T_Rep8_F8'),
 ('V2-C','OSD-248','Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4'),('V2-D','OSD-273','Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83'),('V2-D','OSD-379','RR8_LVR_GC_LAR_YNG_GL5'),
 ('V2-E','OSD-515','RR23_TMS_FLT_F7'),('V2-E','OSD-515','RR23_TMS_FLT_F8'),('V2-E','OSD-515','RR23_TMS_FLT_F9'),('V2-E','OSD-563','RR10_Cb_FLT_WT_F1')]
T=['thymus','heart','liver','muscle','brain','kidney','colon','lung','spleen','adipose','blood']
rows=[]
for cid,st,sa in claimed:
    r=E[(E.study==st)&(E['sample']==sa)].iloc[0]
    k=r.key; m=r.mission
    print('\n==',cid,st,sa,'key=',k,'mission=',m)
    if k is None: continue
    o=E[(E.key==k)&(E.mission==m)]
    for _,q in o.sort_values('study').iterrows():
        top=sorted(((q['f_'+t],t) for t in T),reverse=True)[:3]
        line='  %s %-48s %-10s home=%.2f  top: %s  flag=%s Xist=%.1f Ysum=%.1f'%(q.study,q['sample'][-44:],q.cls,q.f_home,', '.join('%s %.2f'%(b,a) for a,b in top),q.flag,q.Xist,q.Y_sum)
        print(line); rows.append(dict(claim=cid,claimed_study=st,claimed_sample=sa,key=k,other_study=q.study,other_sample=q['sample'],other_cls=q.cls,f_home=q.f_home,flag=q.flag,top3='; '.join('%s %.2f'%(b,a) for a,b in top),Xist=q.Xist,Y_sum=q.Y_sum))
pd.DataFrame(rows).to_csv(X+'same_animal_crosscheck.csv',index=False)
