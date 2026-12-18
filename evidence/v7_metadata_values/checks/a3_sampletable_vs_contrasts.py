"""V7-A part 3: SampleTable condition set vs contrasts-file processed names (same study, same suffix)."""
import csv, glob, os, re, collections
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
rows=[]
for f in sorted(glob.glob(ROOT+'/data/OSD-*/*contrasts*.csv')):
    sf=f.replace('contrasts','SampleTable')
    if not os.path.exists(sf): continue
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace')))
    proc=set(r[1][1:])|set(r[2][1:]) if len(r)>2 else set()
    raw=set()
    for h in r[0][1:]:
        m=re.match(r'^\((.*)\)v\((.*)\)$',h)
        if m: raw|={m.group(1),m.group(2)}
    s=list(csv.reader(open(sf,newline='',encoding='utf-8',errors='replace')))
    cond=[row[1] for row in s[1:] if len(row)>1]
    cs=set(cond)
    if cs==proc: kind='equal_processed'
    elif cs==raw: kind='equal_raw(microarray-style)'
    elif cs<proc: kind='sampletable_subset'
    elif cs>proc: kind='sampletable_superset'
    else: kind='different'
    rows.append((f.split('/')[-2],os.path.basename(f),kind,len(cs),len(proc),sorted(cs-proc)[:3],sorted(proc-cs)[:3]))
c=collections.Counter(r[2] for r in rows); print(c)
for r in rows:
    if r[2] not in('equal_processed',): print(r)
