import csv,re,sys
L="label-reading/tables/"
st=sys.argv[1]
r=list(csv.reader(open(L+st+".csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
n=0
for i,row in enumerate(r[1:],1):
    s=row[ix("source_name")];p=s.split("_");g=p[0];loc=p[1];num=int(p[2]) if p[2].isdigit() else -1
    ti=row[ix("geo_title")];ch=row[ix("geo_characteristics")]
    age=row[ix("Factor Value[Age")].split()[0];sp=row[ix("Factor Value[Spaceflight")];eu=row[ix("Factor Value[Euth")];di=row[ix("Factor Value[Diss")]
    aa=re.search(r"age: (\d+)",ch);aa=aa.group(1) if aa else "?"
    mn=re.search(r"Mouse (\d+)",ti);tn=int(mn.group(1)) if mn else -1
    mm=re.search(r"mouse id: (\d+)",ch);mm=int(mm.group(1)) if mm else -1
    xg=re.search(r"experiment group: ([^|]+)",ch);xg=xg.group(1).strip() if xg else ""
    bad=[]
    gm={"FL":"Space Flight","HC":"Ground Control","VC":"Vivarium Control"}
    if gm.get(g)!=sp: bad.append("group")
    tg=ti.split(", ")[1] if ti.count(",")>=1 else ""
    okt={"FL":["FL"],"HC":["HGC","HC"],"VC":["VGC","VC"]}[g]
    if tg not in okt: bad.append("titlegrp "+tg)
    if xg and not xg.startswith(okt[0]): bad.append("xg "+xg)
    if aa!=age: bad.append("age %s %s"%(aa,age))
    if loc=="ISS" and not (di=="Carcass"): bad.append("diss")
    if loc=="LAR" and not (di=="Upon euthanasia"): bad.append("diss")
    if (g=="FL" and loc=="ISS")!=(eu=="On ISS"): bad.append("euth")
    if loc=="LAR" and eu!="On Earth": bad.append("euth2")
    if i>8 or True:
        if mm!=-1 and mm!=num: bad.append("mouseid %d %d"%(mm,num))
        if tn!=-1 and tn!=num and mm!=-1: bad.append("titlenum %d %d"%(tn,num))
    if bad: n+=1; print(i,s,ti,age,sp,eu,di,xg,bad)
print(st,"rows",len(r)-1,"flagged",n)
