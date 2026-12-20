import zlib,collections
X='downloads/'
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
for f in ['SRR13535298_1','SRR13535294_1']:
    rs=reads(X+f+'.part.gz'); c=collections.Counter()
    for r in rs: c[r[20:50]]+=1   # fixed-offset 30-mer
    print(f,len(rs),'distinct 30-mers at offset 20:',len(c),'most common:')
    for k,v in c.most_common(6): print(' ',k,v)
    gc=sum(r.count('G')+r.count('C') for r in rs)/sum(len(r) for r in rs); print(' GC',round(gc,3))
