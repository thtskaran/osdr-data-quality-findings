import zlib,glob,os,collections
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
SR='TGGAATTCTCGGGTGCCAAGG'   # TruSeq small-RNA 3' adapter
NX='CTGTCTCTTATACACATCT'     # Nextera / Tn5 transposase end
TS='AGATCGGAAGAGC'           # TruSeq read-through adapter
print('file\treads\t%smallRNA_adapter\t%Nextera\t%TruSeq_adapter\tmedian_len_before_smallRNA_adapter\tfrac_inserts_15-35nt')
for p in sorted(glob.glob(X+'c2/*.part.gz')):
    rs=reads(p);N=len(rs); a=n=t=0; ins=[]
    for r in rs:
        i=r.find(SR)
        if i>=0: a+=1; ins.append(i)
        if NX in r: n+=1
        if TS in r: t+=1
    ins.sort()
    med=ins[len(ins)//2] if ins else None
    f=sum(1 for x in ins if 15<=x<=35)/max(1,N)
    print(os.path.basename(p)[:-8],N,round(100*a/N,2),round(100*n/N,2),round(100*t/N,2),med,round(100*f,2),sep='\t')
