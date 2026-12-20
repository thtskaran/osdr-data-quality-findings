import csv,re,collections
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-356.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x==c][0]
c=collections.Counter()
for i,row in enumerate(r[1:],1):
    t=" ".join(row[ix("ena_experiment_title")].split())
    t2=re.sub(r"^.*?: ","",t)
    c[(row[ix("Factor Value[Genotype]")],row[ix("Factor Value[Microgravity Simulation]")],row[ix("Factor Value[Time]")],t2[:90])]+=1
    if "Plant" in row[ix("ena_sample_title")]:
        print(i,[ (h[j],row[j][:200]) for j in range(len(h)) if row[j] and (h[j].startswith("ena") or h[j].startswith("bio"))])
for k,v in sorted(c.items()): print(v,k)
