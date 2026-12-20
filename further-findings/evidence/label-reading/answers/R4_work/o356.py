import csv,re,collections
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-356.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x==c][0]
print([x for x in h if x.startswith("ena") or x.startswith("bios")])
c=collections.Counter()
for i,row in enumerate(r[1:],1):
    a=" ".join(row[ix("biosample_attributes")].split())
    a=re.sub(r"Lane: \d+ \| ","",a); 
    g=(row[ix("Factor Value[Genotype]")],row[ix("Factor Value[Microgravity Simulation]")],row[ix("Factor Value[Time]")])
    ena=" ".join(row[ix("ena_experiment_title")].split())[:100]
    e2=" ".join(row[ix("ena_sample_title")].split())[:60]
    c[(g,re.sub(r"replicate: \d+ \| run number: \d+","",a)[:200],ena[:60],e2)]+=1
for k,v in sorted(c.items()): print(v,k)
