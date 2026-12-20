import csv,re
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-720.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
for i,row in enumerate(r[1:],1):
    sx=row[ix("Factor Value[Sex")];ir=row[ix("Factor Value[Ion")];t=row[ix("Factor Value[Time")]
    ch=row[ix("geo_characteristics")];ti=row[ix("geo_title")]
    d=re.search(r"absorbed radiation dose: ([^;]+)",row[ix("nasa_parameters")]);d=d.group(1) if d else "-"
    asx=re.search(r"Sex: (\w+)",ch).group(1);f=re.search(r"field: (\w+)",ch);f=f.group(1) if f else "-";ad=re.search(r"dose: ([^|]+)",ch);ad=ad.group(1).strip() if ad else "-"
    other=re.sub(r"tissue: left ventricular tissue \| strain: C57Bl/6J \| ","",ch)
    print(i,ti,"|",sx[0],ir[:8],t[:3],d,"|",asx[0],f,ad,"|",other[-50:] if "diet: Normal" not in ch else "")
