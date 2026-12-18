import pandas as pd, glob, re, collections, os
cnt=collections.Counter(); org={}
files=sorted(glob.glob('data/OSD-*/*/s_*.txt'))
print(len(files),'s_ files')
for f in files:
    try: d=pd.read_csv(f,sep='\t',dtype=str)
    except Exception as e: print('ERR',f,e); continue
    osd=re.search(r'OSD-(\d+)',f).group(1)
    cols=[c for c in d.columns if not c.startswith('Term ')]
    for c in cols: cnt[re.sub(r'\.\d+$','',c)]+=1
    oc=[c for c in d.columns if 'Organism' in c]
    org[osd]=d[oc[0]].iloc[0] if oc and len(d) else None
print(collections.Counter(org.values()).most_common(20))
for c,n in cnt.most_common():
    if any(k in c.lower() for k in ['rfid','tag','animal','subject','id','weight','mass','euthan','date','strain','sex','age','dissect','cage','animal']): print(n,c)
