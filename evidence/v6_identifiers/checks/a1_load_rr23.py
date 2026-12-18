import pandas as pd, glob, sys
rows=[]
for n in [463,464,506,512,513,515,525,576,665,666,770]:
    f=glob.glob(f'data/OSD-{n}/*/s_OSD-{n}.txt')[0]
    d=pd.read_csv(f,sep='\t',dtype=str)
    cols=list(d.columns)
    def find(sub):
        return [c for c in cols if sub.lower() in c.lower()]
    print(n,len(d),[c for c in cols if any(k in c for k in ['Body Weight','RFID','ALSDA','Source Description','Euthanasia Date','Strain]','Sex','Spaceflight','Age'])])
    for _,r in d.iterrows():
        rows.append(dict(osd=n,source=r['Source Name'],sample=r['Sample Name'],
          group=r.get(find('Factor Value')[0]),sex=r[find('Characteristics[Sex')[0]],strain=r[find('Characteristics[Strain')[0]],
          wt=r[find('Body Weight upon')[0]], rfid=r[find('RFID')[0]] if find('RFID') else None,
          alsda=r[find('ALSDA')[0]] if find('ALSDA') else None, desc=r[find('Source Description')[0]] if find('Source Description') else None,
          eud=r[find('Euthanasia Date')[0]] if find('Euthanasia Date') else None))
o=pd.DataFrame(rows); o.to_csv('<scratch>/rr23_long.csv',index=False)
print(o.groupby('osd').size())
print(o[o.osd==665].to_string())
