import zlib,glob,os
X='downloads/'
K=24
comp=str.maketrans('ACGT','TGCA'); rc=lambda s:s.translate(comp)[::-1]
seq=''.join(l.strip() for l in open(X+'ref/CP165990.1.fa') if not l.startswith('>')).upper()
S=set()
for i in range(len(seq)-K+1):
    k=seq[i:i+K]; S.add(k); S.add(rc(k))
print('M. arginini reference length',len(seq),'kmers',len(S))
def reads(path):
    d=zlib.decompressobj(31); buf=b''
    with open(path,'rb') as f:
        while True:
            c=f.read(1<<20)
            if not c: break
            try: buf+=d.decompress(c)
            except Exception: break
    L=buf.decode('ascii','ignore').split('\n'); n=len(L)//4
    return [L[4*i+1] for i in range(n-1)][:80000]
print('file\treads\t%reads_with_>=1_Mycoplasma_arginini_24mer\t%reads_with_>=10')
for p in sorted(glob.glob(X+'c2/*.part.gz')):
    rs=reads(p);N=len(rs);a=b=0
    for r in rs:
        h=sum(1 for j in range(len(r)-K+1) if r[j:j+K] in S)
        if h>=1:a+=1
        if h>=10:b+=1
    print(os.path.basename(p)[:-8],N,round(100*a/N,2),round(100*b/N,2),sep='\t')
