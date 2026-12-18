"""Raw-read check: exact 25-mer matches of R1 reads to marker transcripts (Ensembl canonical cDNA, fetched by REST), on the first ~1e5 reads of the raw FASTQ
(partial download by HTTP range). Reports reads hitting each gene per 100,000 reads, and the FASTQ header (instrument:run:flowcell:lane).
Usage: 16_read_kmers.py outfile part1.gz part2.gz ..."""
import sys, gzip, glob, os, re, zlib
ENS='<project>/external/verification/v2_tissue_identity/ens/'
K=25
comp=str.maketrans('ACGT','TGCA')
def rc(s): return s.translate(comp)[::-1]
genes=[os.path.basename(f)[:-3] for f in sorted(glob.glob(ENS+'*.fa'))]
km={}
for g in genes:
    seq=''.join(l.strip() for l in open(ENS+g+'.fa') if not l.startswith('>')).upper()
    for s in (seq,rc(seq)):
        for i in range(0,len(s)-K+1):
            km.setdefault(s[i:i+K],g)
print('genes',genes,'kmers',len(km))
out=open(sys.argv[1],'w')
def readfq(path):
    d=zlib.decompressobj(31)
    buf=b''
    with open(path,'rb') as f:
        while True:
            ch=f.read(1<<20)
            if not ch: break
            try: buf+=d.decompress(ch)
            except zlib.error: break
    lines=buf.decode('ascii','ignore').split('\n')
    n=len(lines)//4
    for i in range(n-1):
        yield lines[4*i],lines[4*i+1]
for p in sys.argv[2:]:
    cnt={g:0 for g in genes}; n=0; hdr={}
    for h,s in readfq(p):
        n+=1
        m=re.search(r'([A-Za-z0-9]+:\d+:[A-Za-z0-9]+:\d+):\d+:\d+:\d+',h)
        if m: hdr[m.group(1)]=hdr.get(m.group(1),0)+1
        hit=set()
        for i in range(0,len(s)-K+1,3):
            g=km.get(s[i:i+K])
            if g: hit.add(g)
        for g in hit: cnt[g]+=1
    line=os.path.basename(p)+'\treads=%d\theaders=%s\t'%(n,hdr)+'\t'.join('%s=%.0f'%(g,cnt[g]/n*1e5) for g in genes)
    print(line); out.write(line+'\n')
