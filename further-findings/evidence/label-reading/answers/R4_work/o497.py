import csv,re,sys
L="label-reading/tables/"
r=list(csv.reader(open(L+sys.argv[1]+".csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x==c][0]
print([x for x in h if x.startswith("Char") or x.startswith("nasa")])
bad=0
for i,row in enumerate(r[1:],1):
    s=row[ix("sample_name")];a=row[ix("biosample_attributes")]
    m=re.search(r"strain: ([^|]+?) \|",a); st=m.group(1).strip() if m else "NONE"
    org=row[ix("biosample_organism")]
    sp=[row[j] for j,x in enumerate(h) if x.lower().startswith("characteristics[organism")][0]
    ok=st.replace("_","-")==s
    if not ok or i<3: print(i,s,"|",st,"|",sp,"|",org,"|",re.findall(r"collection_date: [^|]*",a)[:1], "OK" if ok else "X")
    bad+=not ok
print("bad",bad)
