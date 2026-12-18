"""V7-E refined: columns where >=2 REAL units (excluding Not Applicable/Not Available/see protocol/etc.) occur, with value|unit pair counts.
Writes unit_problems.csv (all real-mixed columns + other issue types)."""
import csv, glob, re, collections, os
ROOT='<project>'
D=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
NA=re.compile(r'^(not applic?c?able|not appplicable|not available|n/?a|na|see protocol|pooled sample|non-irradiated|)$',re.I)
rows=[]
for f in sorted(glob.glob(ROOT+'/data/OSD-*/OSD-*ISA*/[sa]_*.txt')):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if len(r)<2: continue
    h=r[0]
    for i,x in enumerate(h):
        m=re.match(r'^(Factor Value|Characteristics|Parameter Value) ?\[(.*)\]$',x)
        if not m or not(i+1<len(h) and h[i+1].startswith('Unit')): continue
        pairs=collections.Counter()
        for row in r[1:]:
            v=row[i] if i<len(row) else ''; u=row[i+1] if i+1<len(row) else ''
            pairs[(v.strip(),u.strip())]+=1
        real={u for (v,u) in pairs if not NA.match(u)}
        if len(real)>=2:
            # dimension check: different scale of the same quantity?
            rows.append(dict(study=osd,file=os.path.basename(f),column=f'{m.group(1)}[{m.group(2)}]',real_units=' | '.join(sorted(real)),
              pairs=' ; '.join(f'{v}|{u}|n={n}' for (v,u),n in sorted(pairs.items()) if not NA.match(u))[:600]))
with open(D+'checks/e2_unit_pairs_all_mixed.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows),'columns with >=2 real units')
SCALE=re.compile(r'gray|sievert|rad\b|rem',re.I)
for r in rows:
    if re.search(r'dose|LET|energy|rate',r['column'],re.I): print(r['study'],r['column'],'||',r['real_units'],'||',r['pairs'][:260])
