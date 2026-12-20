import sys,csv,glob,re
# usage: isa.py OSD [s|a|all] [colregex ...]  -> prints sample rows with matching columns
osd=sys.argv[1]; kind=sys.argv[2]; pats=sys.argv[3:]
base=f"data/OSD-{osd}/OSD-{osd}_metadata_OSD-{osd}-ISA/"
for f in sorted(glob.glob(base+kind+"_*.txt")):
    print("##",f.split('/')[-1])
    rows=list(csv.reader(open(f,encoding='utf-8',errors='replace'),delimiter='\t'))
    h=rows[0]
    idx=[i for i,c in enumerate(h) if not pats or any(re.search(p,c,re.I) for p in pats)]
    print("\t".join(h[i] for i in idx))
    for r in rows[1:]:
        print("\t".join(r[i] if i<len(r) else '' for i in idx))
