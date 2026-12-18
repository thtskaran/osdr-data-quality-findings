# Which studies mention another OSD/GLDS id in their own ISA metadata text or description? (declared cross-references)
import json,glob,os,re,csv,collections
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
studies=[r['study'] for r in csv.DictReader(open('catalogue/studies.csv'))]
# GLDS<->OSD number map from file names in manifest
glds={}
for l in open('manifest/files.jsonl'):
    d=json.loads(l); m=re.match(r'GLDS-(\d+)_',d['file_name'])
    if m: glds.setdefault(d['study'],set()).add(m.group(1))
g2o={}
for o,gs in glds.items():
    for g in gs: g2o.setdefault(g,set()).add(o)
rows=[]
pat=re.compile(r'\b(OSD|GLDS)-(\d+)\b')
for s in studies:
    d=json.load(open(f'catalogue/dossiers/{s}.json'))
    texts={'description':d.get('description') or ''}
    isa=d.get('isa_dir')
    if isa and os.path.isdir(isa):
        for f in glob.glob(isa+'/*.txt'): texts[os.path.basename(f)]=open(f,errors='replace').read()
    me=s.split('-')[1]
    for src,t in texts.items():
        for m in pat.finditer(t):
            kind,num=m.groups()
            tgt='OSD-'+num if kind=='OSD' else None
            if kind=='GLDS' and num in g2o: tgt=sorted(g2o[num])[0]
            if tgt and tgt!=s and not (kind=='GLDS' and num in glds.get(s,set())):
                ctx=t[max(0,m.start()-100):m.end()+80].replace('\n',' ').replace('\t',' ')
                rows.append((s,tgt,src,ctx))
with open(OUT+'scan_declared_refs.tsv','w') as f:
    f.write('study\tmentions\tin_file\tcontext\n')
    for r in rows: f.write('\t'.join(r)+'\n')
print(len(rows),"mentions of another study in ISA/description;",len({r[0] for r in rows}),"studies")
c=collections.Counter((r[0],r[1]) for r in rows)
for (a,b),n in sorted(c.items(),key=lambda x:int(x[0][0].split('-')[1])): print(a,'->',b,n)
