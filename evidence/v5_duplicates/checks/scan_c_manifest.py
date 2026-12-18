# Route (c): identical files across studies by size (and name stem) in manifest/files.jsonl
import json,re,collections,itertools
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
files=[]
for l in open('manifest/files.jsonl'):
    d=json.loads(l); files.append((d['study'],d['file_name'],d['file_size'],d['category'].strip()))
print("files",len(files))
def stem(n):
    n=re.sub(r'^(GLDS|OSD)-\d+_','',n); return n
bysize=collections.defaultdict(list)
for s,n,z,c in files:
    if z>=1_000_000: bysize[z].append((s,n,c))
# 1) same size AND same name stem across studies
k1=collections.defaultdict(set)
for z,l in bysize.items():
    g=collections.defaultdict(set)
    for s,n,c in l: g[stem(n)].add(s)
    for st,ss in g.items():
        if len(ss)>1: k1[(z,st)]=ss
pairs1=collections.defaultdict(list)
for (z,st),ss in k1.items():
    for a,b in itertools.combinations(sorted(ss,key=lambda x:int(x.split('-')[1])),2): pairs1[(a,b)].append((z,st))
# 2) same size (any name) in different studies, size>=5MB, only data categories (not derived by GeneLab)
pairs2=collections.defaultdict(list)
for z,l in bysize.items():
    if z<5_000_000: continue
    ss=collections.defaultdict(list)
    for s,n,c in l: ss[s].append(n)
    if len(ss)>1:
        for a,b in itertools.combinations(sorted(ss,key=lambda x:int(x.split('-')[1])),2): pairs2[(a,b)].append((z,ss[a][0],ss[b][0]))
nstud=collections.Counter(s for s,_,_,_ in files)
with open(OUT+'scan_c_pairs.tsv','w') as f:
    f.write('studyA\tstudyB\tn_same_size_and_name\tn_same_size_anyname\texample_same_name\texample_same_size\n')
    keys=set(pairs1)|set(pairs2)
    for k in sorted(keys,key=lambda k:(-len(pairs1.get(k,[])),-len(pairs2.get(k,[])))):
        e1=pairs1.get(k,[[None,None]])[0]; e2=pairs2.get(k,[[None,None,None]])[0]
        f.write(f"{k[0]}\t{k[1]}\t{len(pairs1.get(k,[]))}\t{len(pairs2.get(k,[]))}\t{e1[1]} ({e1[0]})\t{e2[1]} ~ {e2[2]} ({e2[0]})\n")
print("pairs same size+name:",len(pairs1),"; pairs same size (>=5MB):",len(pairs2))
for k in sorted(pairs1,key=lambda k:-len(pairs1[k]))[:40]: print(k,len(pairs1[k]),len(pairs2.get(k,[])),pairs1[k][0][1][:70])
print('--- same size only (no same-name), top')
for k in sorted(pairs2,key=lambda k:-len(pairs2[k]))[:40]:
    if k not in pairs1: print(k,len(pairs2[k]),pairs2[k][0])
