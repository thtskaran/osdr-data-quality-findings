import sys,glob,csv,re
n=sys.argv[1]; pat=sys.argv[2] if len(sys.argv)>2 else 's_'
cols=sys.argv[3] if len(sys.argv)>3 else None
for f in sorted(glob.glob(f'data/OSD-{n}/*ISA/{pat}*.txt')):
    print('##',f)
    rows=list(csv.reader(open(f,encoding='utf-8',errors='replace'),delimiter='\t'))
    h=rows[0]
    print(len(rows)-1,'rows')
    for i,c in enumerate(h):
        if cols and not re.search(cols,c,re.I): continue
        vals=[r[i] if i<len(r) else '' for r in rows[1:]]
        u=sorted(set(vals))
        print(i,c,'|',len(u),'uniq |',(u if len(u)<=8 else u[:8]+['...']))
