import csv,re,collections,sys
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-361.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x==c][0]
bad=0
for i,row in enumerate(r[1:],1):
    s=row[ix("sample_name")];a=row[ix("biosample_attributes")]
    st=re.search(r"strain: ([^|]+?) \|",a); st=st.group(1) if st else "NONE"
    cd=re.search(r"collection_date: ([^|]+?) \|",a).group(1)
    loc=re.search(r"geo_loc_name: ([^|]+?) \|",a); loc=loc.group(1) if loc else ""
    sn=row[ix("source_name")]
    sp=row[ix("Characteristics[Organism]")]
    nc=row[ix("nasa_comments")]
    nloc=re.search(r"Sample Location: ([^;]+)",row[ix("nasa_parameters")])
    org=row[ix("biosample_organism")]
    ok=(st==s) and sn.endswith(sp+" "+s) and (sp.split()[0] in org or not org)
    if not ok or i%12==0: print(i,s,"|",st,"|",sn[-40:],"|",org,"|",cd,loc,nloc.group(1) if nloc else "", "ok" if ok else "X")
    if not ok: bad+=1
print("bad",bad)
