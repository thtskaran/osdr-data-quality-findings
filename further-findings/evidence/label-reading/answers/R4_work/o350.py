import csv,re
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-350.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if c in x][0]
bad=0;arch=set();nas=set()
for i,row in enumerate(r[1:],1):
    s=row[ix("sample_name")]; a=row[ix("biosample_attributes")]
    m=re.search(r"strain: ([^|]+?) \|",a); st=m.group(1).strip() if m else None
    ok=st and st.replace("_","-")==s
    if not ok: bad+=1
    print(i,s,"|",st,"OK" if ok else "X", re.findall(r"(?:isolation_source|geo_loc_name|collection_date|host|organism|taxon)[^|]*",a)[:3], row[ix("biosample_accession")])
    arch.add(st); nas.add(s)
print(bad, "set equal:", set(x.replace("_","-") for x in arch if x)==nas)
