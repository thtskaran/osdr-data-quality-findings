import pandas as pd, glob, re, json
files=sorted(glob.glob('data/OSD-*/*/s_*.txt'))
rows=[]; 
def pick(cols,pats,excl=()):
    return [c for c in cols if any(re.search(p,c,re.I) for p in pats) and not any(re.search(e,c,re.I) for e in excl) and not c.startswith('Term ')]
for f in files:
    d=pd.read_csv(f,sep='\t',dtype=str)
    osd=int(re.search(r'OSD-(\d+)',f).group(1))
    oc=[c for c in d.columns if 'Organism' in c]
    if not oc or len(d)==0: continue
    org=d[oc[0]].iloc[0]
    if org not in ('Mus musculus','Rattus norvegicus'): continue
    cols=list(d.columns)
    spec=dict(
      tag=pick(cols,[r'RFID',r'JAXA ID',r'Characteristics\[Subject ID',r'individual identifier']),
      subj=pick(cols,[r'ALSDA.*Subject',r'LSDA.*Subject',r'Characteristics\[Subject\]',r'Study Subject']),
      bio=pick(cols,[r'Biospecimen ID',r'Biospecimen Source']),
      weight=pick(cols,[r'Body Weight',r'Body Mass',r'Carcass Weight',r'Characteristics\[Weight',r'Final body mass'],excl=[r'Index']),
      strain=pick(cols,[r'Characteristics\s?\[(Host )?Strain\]',r'Factor Value\[Strain\]']),
      sex=pick(cols,[r'Characteristics\s?\[sex\]',r'Factor Value\[Sex\]',r'Host Sex']),
      age=pick(cols,[r'Age']),
      date=pick(cols,[r'Euthanasia.*Date',r'Dissection Date',r'Collection Date',r'Launch Date',r'Date of Birth',r'Euthanasia and Dissection']),
      factor=pick(cols,[r'^Factor Value']),
    )
    for i,r in d.iterrows():
        rec=dict(osd=osd,org=org,row=i,source=r['Source Name'],sample=r['Sample Name'])
        for k,cs in spec.items():
            rec[k]=' | '.join(f'{c}={r[c]}' for c in cs if pd.notna(r[c]))
            for c in cs:
                if k in('tag','subj','bio','weight','strain','sex'): rec[k+'_v']=(rec.get(k+'_v','')+' '+str(r[c])).strip() if pd.notna(r[c]) else rec.get(k+'_v','')
        rows.append(rec)
m=pd.DataFrame(rows)
m.to_csv('<scratch>/master_rodent.csv',index=False)
print(len(m),m.osd.nunique())
s=m.groupby('osd').agg(n=('row','size'),org=('org','first'),src=('source','first'),src2=('source','last'),tag=('tag',lambda x:x.iloc[0][:60]),subj=('subj',lambda x:x.iloc[0][:60]),weight=('weight',lambda x:x.iloc[0][:50]))
pd.set_option('display.width',250); pd.set_option('display.max_rows',500); pd.set_option('display.max_colwidth',70)
print(s.to_string())
