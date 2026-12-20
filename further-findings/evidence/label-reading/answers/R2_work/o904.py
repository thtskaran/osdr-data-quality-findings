import csv,re,collections
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("label-reading/tables/OSD-904.csv",newline="")))
print([c for c in rows[0] if c.startswith("Characteristics")])
def g(a,k): return (re.search(k+r": ([^|]*)",a) or [0,""])[1].strip()
cnt=collections.Counter()
for i,r in enumerate(rows,1):
    a=r["geo_characteristics"]; t=r["geo_title"]
    age=r["Factor Value[Age]"].split()[0]; sp=r["Factor Value[Spaceflight]"]; loc=r["Factor Value[Euthanasia Location]"]; dis=r["Factor Value[Dissection Condition]"]
    sn=r["source_name"]
    grp=g(a,"experiment group")
    code={"Vivarium Control":"VGC","Ground Control":"HGC","Space Flight":"FL"}[sp]
    term="TERM" if dis=="Carcass" else "LAR"
    mid=g(a,"mouse id")
    bad=[]
    if not grp.startswith(code) or not grp.endswith(term): bad.append("GRP "+grp)
    if g(a,"age").split()[0]!=age: bad.append("AGE "+g(a,"age"))
    if not t.endswith("Mouse "+mid) or code not in t: bad.append("TITLE")
    if sn.split("_")[-1].lstrip("0")!=mid: bad.append("SRC "+sn)
    if g(a,"Sex")!="female": bad.append("SEX")
    # location
    if (loc=="On ISS")!=(sp=="Space Flight" and term=="TERM"): bad.append("LOC")
    cnt[(age,sp,loc,dis)]+=1
    if bad: print(i,r["sample_name"],sn,t,bad)
for k,v in sorted(cnt.items()): print(v,k)
