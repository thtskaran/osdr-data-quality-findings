# Record-level and file-level comparison of two studies. usage: pair_report.py A B  (numbers)
import sys,json,csv,re,glob,os,collections
A,B=sys.argv[1:3]
d={n:json.load(open(f'catalogue/dossiers/OSD-{n}.json')) for n in (A,B)}
norm=lambda s:re.sub(r'[^a-z0-9]','',(s or '').lower())
print(f"== OSD-{A} vs OSD-{B}")
for n in (A,B):
    x=d[n];print(f"OSD-{n}: {x['title'][:100]} | released {x['released']} | acc {x['source_accession']} | pmid {[p.get('pmid') for p in x['publications']]} | n={x['samples'].get('n')} | mission {x['mission']} | project {x['project_title']}")
print("title identical:",norm(d[A]['title'])==norm(d[B]['title']),"| description identical:",norm(d[A]['description'])==norm(d[B]['description']),
      "| description of one contains other:",norm(d[A]['description']) in norm(d[B]['description']) or norm(d[B]['description']) in norm(d[A]['description']))
sm={n:[r for r in csv.DictReader(open('catalogue/samples.csv')) if r['study']==f'OSD-{n}'] for n in (A,B)}
na={r['sample'] for r in sm[A]};nb={r['sample'] for r in sm[B]}
print("sample names: A",len(na),"B",len(nb),"shared exact",len(na&nb),"shared after normalising",len({norm(x) for x in na}&{norm(x) for x in nb}))
# manifest files
fl={n:{} for n in (A,B)}
for l in open('manifest/files.jsonl'):
    x=json.loads(l)
    for n in (A,B):
        if x['study']==f'OSD-{n}': fl[n][x['file_name']]=(x['file_size'],x['category'].strip())
st=lambda nm:re.sub(r'^(GLDS|OSD|LSDS)-\d+_','',nm)
ka={(st(k),v[0]):k for k,v in fl[A].items()};kb={(st(k),v[0]):k for k,v in fl[B].items()}
sh=set(ka)&set(kb)
big=[k for k in sh if k[1]>=100000]
print("files: A",len(fl[A]),"B",len(fl[B]),"same name-stem+size:",len(sh),"(>=100KB:",len(big),")")
cats=collections.Counter(fl[A][ka[k]][1] for k in sh);print("   by category:",dict(cats))
print("   example:",[k[0][:60] for k in list(sh)[:3]])
# md5s on disk
def md5s(n):
    m={}
    for f in glob.glob(f'data/OSD-{n}/*md5sum*.tsv'):
        for ln in open(f):
            p=ln.rstrip('\n').split('\t')
            if len(p)>=2 and re.fullmatch(r'[0-9a-f]{32}',p[-1]) : m[p[0] if len(p)==2 else p[1]]=p[-1]
    return m
ma,mb=md5s(A),md5s(B)
if ma and mb:
    inv=collections.defaultdict(list)
    for k,v in mb.items(): inv[v].append(k)
    hits=[(k,inv[v]) for k,v in ma.items() if v in inv]
    print("md5 lists on disk: A",len(ma),"B",len(mb),"A files whose md5 appears in B:",len(hits),[h[0][:50] for h in hits[:3]])
else: print("md5 lists on disk: A",len(ma),"B",len(mb))
