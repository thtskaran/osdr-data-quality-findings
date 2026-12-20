import csv,re
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-906.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
for i,row in enumerate(r[1:],1):
    s=row[ix("source_name")];g=s.split("_")[0];loc=s.split("_")[1];num=int(s.split("_")[2])
    ti=row[ix("geo_title")];ch=row[ix("geo_characteristics")];lib=row[ix("geo_description")]
    age=row[ix("Factor Value[Age")].split()[0];sp=row[ix("Factor Value[Spaceflight")];eu=row[ix("Factor Value[Euth")];di=row[ix("Factor Value[Diss")]
    tg=ti.split(", ")[1];tn=int(re.search(r"Mouse (\d+)",ti).group(1))
    aa=re.search(r"age: (\d+)",ch).group(1)
    tr=re.search(r"treatment: (\w+)|experim\w*: ([^|]+)",ch)
    bad=[]
    gm={"FL":"Space Flight","HC":"Ground Control","VC":"Vivarium Control"}
    if gm[g]!=sp: bad.append("group-vs-NASAfactor")
    if {"FL":["FL","LAR"],"HC":["HGC","HC","LAR"],"VC":["VGC","VC","LAR"]}[g] and tg not in {"FL":["FL","LAR"],"HC":["HGC","HC"],"VC":["VGC"]}[g]: bad.append("titlegrp "+tg)
    if aa!=age: bad.append("age")
    if (loc=="ISS")!=("On ISS"==eu) and not (loc=="ISS" and eu=="On Earth" and g!="FL"): bad.append("loc")
    if (loc=="ISS")!=(di=="Carcass") and loc!="LAR": bad.append("diss")
    if loc=="LAR" and di!="Upon euthanasia": bad.append("diss2")
    if i>8 and tn!=num: bad.append("num %d %d"%(tn,num))
    if i<=8: 
        pass
    mm=re.search(r"mouse id: (\d+)",ch)
    if mm and int(mm.group(1))!=num: bad.append("mouseid")
    if bad: print(i,s,ti,age,sp,eu,di,bad)
print("done")
