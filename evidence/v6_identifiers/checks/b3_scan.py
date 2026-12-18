# Exhaustive cross-study scan of per-animal fields for rodent missions.  Writes identifier_conflicts.csv
import pandas as pd, numpy as np, glob, re, sys, collections
OUT=sys.argv[1]
files=sorted(glob.glob('data/OSD-*/*/s_*.txt'))
MANUAL_MISSION={478:'RR9',343:'RR9',536:'RR9',242:'RR9',420:'RR9',421:'RR9',557:'RR9',568:'RR9',583:'RR9'}
def mission_from_source(s):
    t=s.upper()
    m=re.match(r'^(RRRM-?\d+|RR-?\d+|MHU-?\d+|BION-?M\d)[_\- ]',t)
    return re.sub(r'[-_ ]','',m.group(1)) if m else None
def fcat(c):
    l=c.lower()
    if l.startswith('term ') or l.startswith('unit'): return None
    if re.search(r'rfid|jaxa id|lsda source name|characteristics\[subject id',l): return 'tag'
    if re.search(r'(alsda|lsda).*subject id|biospecimen subject',l): return 'subject_id'
    if re.search(r'weight|mass',l) and re.search(r'partial|tissue|sample weight|thymus|adipose|index',l): return None
    m=re.search(r'body weight (upon|at) (\w+)|body mass at (\w+)|final body mass|characteristics\[weight',l)
    if m: return 'body_weight_'+re.sub(r'[^a-z]','',(m.group(0)).replace('body weight','').replace('body mass','').replace('at','').replace('upon','')) 
    if 'carcass weight' in l: return 'carcass_weight'
    if re.search(r'characteristics\s?\[(host )?strain\]',l): return 'strain'
    if re.search(r'characteristics\s?\[sex\]|host sex',l): return 'sex'
    if re.search(r'age at launch',l): return 'age_launch'
    if re.search(r'age at (euthanasia|sample|harvest)|characteristics\[age\]',l): return 'age_euth'
    if re.search(r'factor value\[age\]',l): return 'age_factor'
    if 'weight' in l: return None
    if re.search(r'euthanasia.*date|euthanasia and dissection',l): return 'euth_date'
    if re.search(r'dissection date',l): return 'dissection_date'
    if re.search(r'launch date',l): return 'launch_date'
    if re.search(r'factor value\[(spaceflight|group)',l): return 'group'
    if re.search(r'animal source',l): return 'animal_source'
    if re.search(r'characteristics\[genotype\]|factor value\[genotype\]',l): return 'genotype'
    return None
def canon_group(v):
    l=v.lower()
    if re.search(r'viv|vgc',l): return 'VIV'
    if re.search(r'ground|\bgc\b|hgc|habitat',l): return 'GC'
    if re.search(r'basal|baseline|bsl',l): return 'BSL'
    if re.search(r'flight|flt|iss|space',l): return 'FLT'
    return l
def norm(cat,v):
    v=str(v).strip()
    if v.lower() in ('','nan','not applicable','not available','na','n/a','none'): return None
    if cat=='tag':
        if not re.fullmatch(r'[0-9A-Fa-f]{3,10}',v): return None
        return v.upper().lstrip('0')
    if cat.startswith('body_weight') or cat=='carcass_weight':
        try: return round(float(re.sub(r'[^\d.]','',v)),1)
        except: return v.lower()
    if cat in('strain','sex','genotype','animal_source'): return re.sub(r'[^a-z0-9]','',v.lower())
    if cat in('age_launch','age_euth','age_factor'):
        m=re.search(r'[\d.]+(?:\s*-\s*[\d.]+)?',v); return m.group(0).replace(' ','') if m else v.lower()
    if cat.endswith('date'):
        t=pd.to_datetime(v,errors='coerce',dayfirst=True)
        return t.strftime('%Y-%m-%d') if pd.notna(t) else v.lower()
    if cat=='group': return canon_group(v)
    return v.lower()
rec=[]
for f in files:
    osd=int(re.search(r'OSD-(\d+)',f).group(1))
    d=pd.read_csv(f,sep='\t',dtype=str)
    oc=[c for c in d.columns if 'Organism' in c]
    if not oc or len(d)==0 or d[oc[0]].iloc[0] not in('Mus musculus','Rattus norvegicus'): continue
    cm=collections.defaultdict(list)
    for c in d.columns:
        k=fcat(c)
        if k: cm[k].append(c)
    for i,r in d.iterrows():
        src=str(r['Source Name']); mis=mission_from_source(src) or MANUAL_MISSION.get(osd)
        if not mis: continue
        for cat,cs in cm.items():
            for c in cs:
                if pd.isna(r[c]): continue
                nv=norm(cat,r[c])
                if nv is None: continue
                rec.append((mis,re.sub(r'[^a-z0-9]','',src.lower()),src,osd,r['Sample Name'],cat,c,str(r[c]).strip(),nv))
R=pd.DataFrame(rec,columns='mission key source osd sample field column raw norm'.split())
R['norm']=R.norm.astype(str)
print('records',len(R),'studies',R.osd.nunique(),'missions',R.mission.value_counts().to_dict())
out=[]
for (mis,key,cat),g in R.groupby(['mission','key','field']):
    # strip the mission prefix variants so 'rr1bslm1' etc. stay comparable (already normalized)
    # across studies
    studies=g.osd.unique()
    byv=g.groupby('norm').agg(n=('osd','size'),studies=('osd',lambda x:sorted(set(x))),raws=('raw',lambda x:sorted(set(x))))
    if len(byv)>1:
        out.append(dict(mission=mis,animal_key=g.source.iloc[0],field=cat,kind='across_or_within_study',n_distinct=len(byv),
            values=' || '.join(f"{idx}: studies {row.studies} raw {row.raws}" for idx,row in byv.iterrows())))
    # formatting-only differences: same norm, different raw
    else:
        raws=sorted(set(g.raw))
        if len(raws)>1 and True:
            out.append(dict(mission=mis,animal_key=g.source.iloc[0],field=cat,kind='formatting_only',n_distinct=1,values=' || '.join(f"{r}: studies {sorted(set(g[g.raw==r].osd))}" for r in raws)))
O=pd.DataFrame(out)
O.to_csv(OUT,index=False)
print(O.groupby(['kind','field']).size())
