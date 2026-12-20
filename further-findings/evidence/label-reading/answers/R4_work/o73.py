import csv,re,collections
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-73.csv",newline='')));h=r[0]
g=lambda row,c:" ".join(row[[j for j,x in enumerate(h) if c in x][0]].split())
cnt=collections.Counter()
for i,row in enumerate(r[1:],1):
    t=g(row,"Factor Value[Time").split()[0];d=g(row,"Factor Value[Absorbed").split()[0];ir=g(row,"Factor Value[Ioniz")
    c=g(row,"geo_characteristics");ds=g(row,"geo_description")
    rad=re.search(r"radiation: (\S+)",c).group(1);dd=re.search(r"dose \(gray\): (\S+)",c).group(1);tt=re.search(r"time \(hour\): *(\S*)",c).group(1)
    cnt[(ir,rad)]+=1
    if dd!=d or (tt and tt!=t): print("MISMATCH",i,t,d,ir,c)
    cnt[("desc",ds[:100])]+=1
for k,v in cnt.items(): print(k,v)
