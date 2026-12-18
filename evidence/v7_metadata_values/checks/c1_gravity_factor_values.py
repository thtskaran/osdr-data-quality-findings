"""V7-C/D: every value of every gravity-type factor, with counts per (factor, value, #studies, #samples, example studies).
Classification is done afterwards by rules in c2."""
import csv, glob, collections, re
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/checks/'
FACT=['Altered Gravity','Microgravity Simulation','Hindlimb Unloading','Hindlimb unloading','Hypergravity','Partial Weight Bearing',
 'Altered Gravity Simulator','Simulated Microgravity','Gravity environment at imbibition','Hindlimb Reloading Duration','Hindlimb Unloading Duration',
 'Altered Gravity Duration','Hypergravity Duration','Payload']
agg=collections.defaultdict(lambda:[set(),0])
for f in sorted(glob.glob(ROOT+'/data/OSD-*/OSD-*ISA*/s_*.txt')):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if not r: continue
    h=r[0]
    for i,x in enumerate(h):
        m=re.match(r'^Factor Value ?\[(.*)\]$',x)
        if m and m.group(1) in FACT:
            for row in r[1:]:
                v=row[i] if i<len(row) else ''
                # unit column follows?
                unit=''
                if i+1<len(h) and h[i+1].startswith('Unit'): unit=row[i+1] if i+1<len(row) else ''
                key=(m.group(1),v,unit)
                agg[key][0].add(osd); agg[key][1]+=1
with open(OUT+'c1_gravity_factor_values_raw.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['factor','value','unit','n_studies','n_samples','studies'])
    for (fa,v,u),(s,n) in sorted(agg.items()): w.writerow([fa,v,u,len(s),n,' '.join(sorted(s,key=lambda x:int(x[4:])))[:300]])
print(len(agg))
