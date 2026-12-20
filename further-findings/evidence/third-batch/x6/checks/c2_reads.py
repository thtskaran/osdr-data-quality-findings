import zlib, sys, glob, os, collections
X='downloads/'
K=24
def readfa(p):
    s=''.join(l.strip() for l in open(p) if not l.startswith('>')); return s.upper()
comp=str.maketrans('ACGT','TGCA')
def rc(s): return s.translate(comp)[::-1]
def kmers(s):
    out=set()
    for i in range(len(s)-K+1):
        k=s[i:i+K]
        if 'N' in k: continue
        out.add(k); out.add(rc(k))
    return out
def build(files):
    S=set()
    for f in files: S|=kmers(readfa(X+'ref/'+f))
    return S
ref={}
ref['rRNA_mouse']=build(['NR_046233.2.fa']); ref['rRNA_human']=build(['NR_046235.3.fa'])
ref['mt_mouse']=build(['NC_005089.1.fa']); ref['mt_human']=build(['NC_012920.1.fa'])
ref['mRNA_mouse']=build(['NM_007393.5.fa','NM_008084.3.fa','NM_001289726.1.fa']); ref['mRNA_human']=build(['NM_001101.5.fa','NM_002046.7.fa'])
pairs=[('rRNA','rRNA_mouse','rRNA_human'),('mt','mt_mouse','mt_human'),('mRNA(Actb,Gapdh)','mRNA_mouse','mRNA_human')]
# species-specific k-mers: present in one species' reference but not the other's
spec={}
for n,a,b in pairs:
    spec[n+'_mouse_only']=ref[a]-ref[b]; spec[n+'_human_only']=ref[b]-ref[a]; spec[n+'_shared']=ref[a]&ref[b]
    print(n,'k-mers: mouse-only',len(spec[n+'_mouse_only']),'human-only',len(spec[n+'_human_only']),'shared',len(spec[n+'_shared']))
def reads(path,maxreads=80000):
    d=zlib.decompressobj(31); buf=b''
    with open(path,'rb') as f:
        while True:
            c=f.read(1<<20)
            if not c: break
            try: buf+=d.decompress(c)
            except Exception: break
    L=buf.decode('ascii','ignore').split('\n')
    n=(len(L)//4)
    return [L[4*i+1] for i in range(n-1)][:maxreads]
AD='CTGTCTCTTATACACATCT'
print('file\treads\tpct_adapter\tmedian_insert\tpct_len<40_after_trim\t'+'\t'.join(f'{k}' for k in spec))
res=[]
for p in sorted(glob.glob(X+'c2/*.part.gz')):
    rs=reads(p); N=len(rs)
    ad=0; ins=[]
    cnt=collections.Counter()
    for r in rs:
        i=r.find(AD)
        ins.append(i if i>=0 else len(r))
        if i>=0: ad+=1
        t=r[:i] if i>=0 else r
        hit=set()
        for j in range(0,max(0,len(t)-K+1)):
            k=t[j:j+K]
            for name,S in spec.items():
                if k in S: hit.add(name)
        for h in hit: cnt[h]+=1
    ins.sort()
    print(os.path.basename(p)[:-8],N,round(100*ad/N,1),ins[len(ins)//2],round(100*sum(1 for x in ins if x<40)/N,1),*[round(100*cnt[k]/N,2) for k in spec],sep='\t')
