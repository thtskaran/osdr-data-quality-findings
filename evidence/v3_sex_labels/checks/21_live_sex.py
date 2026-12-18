"""Step 21: live NASA OSDR metadata (osdr.nasa.gov/osdr/data/osd/meta/<n>) -> recorded sex per sample today, compared with the local copy."""
import urllib.request, json, os, time, sys, pandas as pd
UA={'User-Agent':'research-client/1.0 (research@example.org)'}
D='external/verification/v3_sex_labels/live'; os.makedirs(D,exist_ok=True)
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
studies=sys.argv[1:]
rows=[]
for s in studies:
    n=s.split('-')[1]; p=f'{D}/meta_{n}.json'
    if not os.path.exists(p):
        try:
            b=urllib.request.urlopen(urllib.request.Request(f'https://osdr.nasa.gov/osdr/data/osd/meta/{n}',headers=UA),timeout=120).read(); open(p,'wb').write(b); time.sleep(0.5)
        except Exception as e: print(s,'FAIL',e); continue
    j=json.load(open(p)); st=j['study'][s]['studies'][0]
    cats={c['@id']:c['characteristicType']['annotationValue'] if isinstance(c.get('characteristicType'),dict) else str(c.get('characteristicType')) for c in st.get('characteristicCategories',[])}
    fac={f['@id']:f.get('factorName','') for f in st.get('factors',[])}
    for sm in st['materials']['samples']:
        sex=None
        for fv in sm.get('factorValues',[]):
            if fac.get(fv.get('category',{}).get('@id'),'').lower() in('sex','gender'):
                v=fv.get('value'); sex=v['annotationValue'] if isinstance(v,dict) else v
        for ch in sm.get('characteristics',[]):
            cn=cats.get(ch['category']['@id'],'').lower()
            if cn in('sex','gender'):
                v=ch['value']; sex=v['annotationValue'] if isinstance(v,dict) else v
        rows.append((s,sm['name'],sex))
L=pd.DataFrame(rows,columns=['study','sample','live_sex'])
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples_v2.csv'); isa['sex_raw']=isa.rec2.fillna('')
m=L.merge(isa[isa.study.isin(studies)][['study','sample','sex_raw']],on=['study','sample'],how='outer',indicator=True)
m['same']=m.live_sex.fillna('').str.lower().str.strip()==m.sex_raw.fillna('').str.lower()
print(m._merge.value_counts().to_dict()); print('differences live vs local:',(~m.same).sum())
print(m[~m.same].head(40).to_string())
m.to_csv('external/verification/v3_sex_labels/live_vs_local_sex.csv',index=False)
