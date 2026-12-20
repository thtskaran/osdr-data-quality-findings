# Build X-linked and autosomal (chr2) CDS 25-mer sets for a read-based sex test (X:autosome dosage; female ~1.0, male ~0.5).
import urllib.request,json,time,random
R='downloads/'
H={'User-Agent':'research-client/1.0','Accept':'application/json'}
def get(u):
    time.sleep(0.35)
    for t in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read())
        except Exception as e: time.sleep(2)
    return None
def genes(chrom,start,end):
    d=get(f'https://rest.ensembl.org/overlap/region/mouse/{chrom}:{start}-{end}?feature=gene;biotype=protein_coding')
    return [(g['id'],g['external_name'] if 'external_name' in g else '') for g in (d or []) if g.get('biotype')=='protein_coding']
random.seed(1)
def collect(chrom,length,step=4_900_000,n=330):
    out=[]
    for s in range(1,length,step): out+=genes(chrom,s,min(s+step-1,length))
    random.shuffle(out); return out[:n]
X=collect('X',171031299); A=collect('2',182113224)
print(len(X),len(A))
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
def cds(i):
    d=get(f'https://rest.ensembl.org/sequence/id/{i}?type=cds;multiple_sequences=1')
    if not d: return None
    return max((x['seq'] for x in d),key=len)
K=25
sets={'X':{}, 'A':{}}
for cls,gl in (('X',X),('A',A)):
    for gid,name in gl:
        s=cds(gid)
        if not s or len(s)<600: continue
        for t in (s,rc(s)):
            for j in range(0,len(t)-K+1): sets[cls].setdefault(t[j:j+K],gid)
common=set(sets['X'])&set(sets['A'])
for c in common: sets['X'].pop(c,None); sets['A'].pop(c,None)
print('kmers X',len(sets['X']),'A',len(sets['A']))
json.dump({'X':list(sets['X']),'A':list(sets['A'])},open(R+'xa_kmers.json','w'))
