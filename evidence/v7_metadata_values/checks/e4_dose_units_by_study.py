import csv,glob,re,collections
c=collections.Counter(); st=collections.defaultdict(set)
for f in glob.glob('<project>/data/OSD-*/OSD-*ISA*/[sa]_*.txt'):
    osd=f.split('/')[-3]
    r=list(csv.reader(open(f,newline='',encoding='utf-8',errors='replace'),delimiter='\t'))
    if len(r)<2: continue
    h=r[0]
    for i,x in enumerate(h):
        if re.match(r'^(Factor Value|Parameter Value) ?\[(absorbed radiation dose|Absorbed Radiation Dose)\]$',x) and i+1<len(h) and h[i+1].startswith('Unit'):
            for u in {row[i+1] for row in r[1:] if i+1<len(row) and row[i+1].strip()}:
                st[u].add(osd)
for u,s in sorted(st.items(),key=lambda kv:-len(kv[1])): print(u,len(s))
