"""V7-E: scan every Factor Value / Characteristics / Parameter Value column in every ISA study (s_) and assay (a_) file.
For each (study,file,column): distinct units used in the following Unit column, #numeric values with blank unit, numeric values, text values with embedded unit.
Flags: MIXED_UNITS (>=2 distinct non-empty units in one column), MISSING_UNIT (numeric value, unit blank, while other rows have a unit, or column semantically needs unit),
EMBEDDED_UNIT (value text contains a unit word)."""
import csv, glob, re, collections, os
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
KEY=re.compile(r'dose|rate|duration|age|time|concentration|temperature|distance|LET|energy|fluence|weight|mass|volume|speed|rpm|altitude|depth|length|pressure|frequency|period|interval|exposure|amount|density|ph\b|day|hour',re.I)
UNITWORDS=re.compile(r'\b(gray|Gy|cGy|centigray|mGy|milligray|rad|sievert|Sv|mSv|day|days|hour|hours|week|weeks|minute|minutes|second|seconds|month|months|year|years|percent|%|micromolar|millimolar|molar|nanomolar|degree|celsius|gram|milligram|microgram|kilogram|mg|kg|ug|litre|liter|ml|ul)\b',re.I)
NUM=re.compile(r'^[<>~≈]?\s*-?\d+(\.\d+)?([eE][-+]?\d+)?$')
rows=[]
for f in sorted(glob.glob(ROOT+'/data/OSD-*/OSD-*ISA*/[sa]_*.txt')):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if len(r)<2: continue
    h=r[0]
    for i,x in enumerate(h):
        m=re.match(r'^(Factor Value|Characteristics|Parameter Value) ?\[(.*)\]$',x)
        if not m: continue
        hasunit = i+1<len(h) and h[i+1].startswith('Unit')
        vals=[row[i] if i<len(row) else '' for row in r[1:]]
        units=[row[i+1] if hasunit and i+1<len(row) else '' for row in r[1:]]
        nums=[v for v in vals if NUM.match(v.strip())]
        blank_unit_num=sum(1 for v,u in zip(vals,units) if NUM.match(v.strip()) and not u.strip())
        du=collections.Counter(u for u in units if u.strip())
        emb=sum(1 for v in vals if UNITWORDS.search(v) and re.search(r'\d',v))
        flags=[]
        if len(du)>=2: flags.append('MIXED_UNITS')
        if nums and blank_unit_num and KEY.search(m.group(2)): flags.append('NUMERIC_NO_UNIT')
        if emb and KEY.search(m.group(2)): flags.append('EMBEDDED_UNIT_IN_VALUE')
        if flags:
            rows.append(dict(study=osd,file=os.path.basename(f),kind=m.group(1),column=m.group(2),flags=';'.join(flags),
                units=' | '.join(f'{k}:{v}' for k,v in du.most_common()),n_rows=len(vals),n_numeric=len(nums),n_numeric_blank_unit=blank_unit_num,
                n_embedded=emb,examples=' | '.join(sorted(set(vals))[:8])[:300]))
with open(OUT+'checks/e1_unit_scan_raw.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
c=collections.Counter()
for r in rows:
    for fl in r['flags'].split(';'): c[(fl,r['column'])]+=1
print(len(rows)); 
for (fl,col),n in sorted(c.items(),key=lambda kv:(kv[0][0],-kv[1])): print(fl,col,n)
