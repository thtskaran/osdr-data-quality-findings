import csv,re,collections
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-51.csv",newline='')));h=r[0]
g=lambda row,c:" ".join(row[[j for j,x in enumerate(h) if c in x][0]].split())
codes=collections.Counter(); out=[]
for i,row in enumerate(r[1:],1):
    t=g(row,"Factor Value[Tissue]");b=g(row,"Factor Value[Bed");tr=g(row,"Factor Value[Treat");ti=g(row,"geo_title");sn=g(row,"geo_source_name");acc=g(row,"geo_accession")
    m=re.search(r": (\w+?)_?(\d?)([SV])(pre|post)_(\d+)",ti)
    code=m.groups() if m else None
    tis="Soleus" if "soleus" in ti else "Vastus Lateralis" if "vastus" in ti else "?"
    brt="Post" if ti.startswith("Post") else "Pre" if ti.startswith("Pre") else "?"
    bad=[]
    if tis.lower() not in t.lower(): bad.append("tissue")
    if i%2==1 and not b.startswith(brt): bad.append("BR")
    if i%2==0 and not (b.startswith("Pre") and "pool" in t and tr=="Not Applicable"): bad.append("pool")
    if not m: bad.append("notitle")
    if bad: out.append((i,bad,t,b,tr,ti))
    if i%2==1: codes[(m.group(1) if m else ti[:30],tr)]+=1
print(codes)
for o in out: print(o)
accs=collections.Counter(g(row,"geo_accession") for row in r[1:]);print(collections.Counter(accs.values()))
# odd row consistency: row i and i+1 same accession
print(sum(1 for i in range(1,len(r)-1,2) if g(r[i],"geo_accession")!=g(r[i+1],"geo_accession")))
print(set(g(r[i],"geo_source_name") for i in range(1,len(r)))-set())
