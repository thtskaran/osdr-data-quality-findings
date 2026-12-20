import csv,re,sys
L="label-reading/tables/"
st=sys.argv[1]
r=list(csv.reader(open(L+st+".csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
n=lambda x:" ".join(x.split())
for i,row in enumerate(r[1:],1):
    ir=n(row[ix("Factor Value[Ion")]);d=n(row[ix("Factor Value[Abs")]);dn=n(row[ix("Characteristics[Donor")])
    ti=n(row[ix("geo_title")]);sn=n(row[ix("source_name")]);ch=n(row[ix("geo_characteristics")])
    dd=re.sub(r"\s*\(.*?\)","",d).replace(" gray","")
    m=re.search(r"blood ([\d.]+)Gy (\w[\w-]*)",ti)
    tg,tk=(m.group(1),m.group(2)) if m else ("?","?")
    dm=re.search(r"donor: (Donor \d+)",ch);dm=dm.group(1) if dm else "?"
    bad=[]
    if dm!=dn: bad.append("donor")
    if ti!=sn[:len(ti)]: bad.append("title!=source")
    print(i,ir[:6],d[:34],dn,"|",ti,"|",dm,"X" if bad else "",bad if bad else "")
