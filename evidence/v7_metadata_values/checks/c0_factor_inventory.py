"""Inventory all factor-value columns (name -> n studies, n samples, units column present) across all ISA study files."""
import csv, glob, collections, re
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/checks/'
names=collections.defaultdict(lambda:[set(),0])
for f in sorted(glob.glob(ROOT+'/data/OSD-*/OSD-*ISA*/s_*.txt')):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if not r: continue
    h=r[0]
    for i,x in enumerate(h):
        m=re.match(r'^Factor Value ?\[(.*)\]$',x)
        if m:
            n=m.group(1); names[n][0].add(osd); names[n][1]+=len(r)-1
with open(OUT+'c0_factor_inventory.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['factor','n_studies','n_samples']); 
    for k,(s,n) in sorted(names.items(),key=lambda kv:-len(kv[1][0])): w.writerow([k,len(s),n])
print(len(names)); 
for k,(s,n) in sorted(names.items(),key=lambda kv:-len(kv[1][0])): print(len(s),n,k)
