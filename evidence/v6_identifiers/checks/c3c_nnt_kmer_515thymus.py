# Count reads containing exact 27-mers from each Nnt exon (ENSMUST00000099149 exons 1-17), either strand.
# 6J carries a deletion of Nnt exons 7-11 (Freeman 2006 numbering); expect ~0 reads there in 6J, normal in 6N.
import json, sys, glob, zlib, os, re
K=27
base='external/verification/v6_identifiers/nnt/'
ex=json.load(open(base+'exons202.json'))
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
kmers={}
seqs=[]
for i,(eid,s,e) in enumerate(ex,1):
    q=''.join(open(base+f'exon_{eid}.txt').read().split()).upper()
    seqs.append(q)
    for j in range(len(q)-K+1):
        for m in (q[j:j+K], rc(q[j:j+K])):
            kmers.setdefault(m,set()).add(i)
# drop k-mers shared by several exons
kmers={k:next(iter(v)) for k,v in kmers.items() if len(v)==1}
nk=[0]*18
for k,v in kmers.items(): nk[v]+=1
def reads(path,maxreads=6_000_000):
    d=zlib.decompressobj(31); rem=b''; li=0; n=0
    with open(path,'rb') as fh:
        while True:
            chunk=fh.read(1<<20)
            if not chunk: break
            try: out=d.decompress(chunk)
            except zlib.error: return
            parts=(rem+out).split(b'\n'); rem=parts[-1]
            for line in parts[:-1]:
                if li%4==1:
                    yield line.decode(); n+=1
                    if n>=maxreads: return
                li+=1
print('sample\treads\t'+'\t'.join(f'e{i}' for i in range(1,18))+'\tdel(7-11)_reads\tflank_reads\tdel_per_kb_vs_flank_per_kb')
for path in sorted(glob.glob(base+'reads/515thy*.fq.gz')):
    cnt=[0]*18; N=0
    for r in reads(path):
        N+=1
        hit=set()
        for j in range(0,len(r)-K+1,2):
            v=kmers.get(r[j:j+K])
            if v: hit.add(v)
        for v in hit: cnt[v]+=1
    L=lambda idx: sum(len(seqs[i-1]) for i in idx)
    dele=sum(cnt[i] for i in range(7,12)); fl=sum(cnt[i] for i in list(range(1,7))+list(range(12,18)))
    ratio=(dele/L(range(7,12)))/((fl/L(list(range(1,7))+list(range(12,18))))+1e-9)
    print(os.path.basename(path)+f'\t{N}\t'+'\t'.join(str(c) for c in cnt[1:])+f'\t{dele}\t{fl}\t{ratio:.3f}')
