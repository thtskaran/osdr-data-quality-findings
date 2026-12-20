import csv,re
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-410.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
for i,row in enumerate(r[1:],1):
    d=row[ix("Factor Value[Absorbed")].split()[0];t=row[ix("Factor Value[Time")].split()[0]
    sv=row[ix("Characteristics[Study")]
    ch=row[ix("geo_characteristics")];ti=row[ix("geo_title")];src=row[ix("source_name")]
    ad=re.search(r"dose: ([\d.]+) Gy",ch).group(1);at=re.search(r"time: (\d+) hr",ch).group(1);av=re.search(r"volunteer: (\d+)",ch).group(1)
    td=re.search(r"Blood-([\d.]+)Gy-(\d+)hr-rep(\d+)",ti)
    bad=[]
    if float(ad)!=float(d): bad.append("dose")
    if at!=t: bad.append("time")
    if "volunteer "+av!=sv: bad.append("vol")
    if not td or float(td.group(1))!=float(d) or td.group(2)!=t: bad.append("title")
    if src!=ti: bad.append("srcname")
    if row[ix("Factor Value[Ioni")].startswith("sham")!=(float(d)==0): bad.append("irr")
    desc=row[ix("geo_description")]
    if f"{ad} Gy" not in desc.replace("0.00","0") and float(ad)!=0 : bad.append("desc?"+desc[:60])
    print(i,d,t,sv,"|",ti,"|",ad,at,av, bad if bad else "")
