# Count reads that match exact 25-mers (stride 3, either strand) inside each exon of the canonical Nnt transcript.
import sys,zlib,json,glob,os,re,collections
R='<project>'
E=R+'/external/verification/x4_fields_second_check/nnt/'
K=25
seq=''.join(l.strip() for l in open(E+'cdna.fa') if not l.startswith('>')).upper()
L=json.load(open(E+'exon_lengths.json'))
assert sum(L)==len(seq),(sum(L),len(seq))
bounds=[];p=0
for l in L: bounds.append((p,p+l)); p+=l
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
idx={}
dup=set()
for ei,(a,b) in enumerate(bounds):
    for i in range(a,b-K+1):
        km=seq[i:i+K]
        for k in (km,rc(km)):
            if k in idx and idx[k]!=ei: dup.add(k)
            idx[k]=ei
for k in dup: idx.pop(k,None)
exon_kmers=collections.Counter(idx.values())
def reads(path,maxreads):
    d=zlib.decompressobj(31); buf=b''; pend=[]; n=0
    with open(path,'rb') as f:
        while True:
            chunk=f.read(1<<20)
            if not chunk: break
            try: out=d.decompress(chunk)
            except zlib.error: break
            buf+=out
            lines=buf.split(b'\n'); buf=lines.pop()
            pend.extend(lines)
            while len(pend)>=4:
                rec=pend[:4]; del pend[:4]
                yield rec[1].decode(); n+=1
                if n>=maxreads: return
res=[]
SM=sys.argv[1] if len(sys.argv)>1 else 'e_samples.tsv'; OUTN=sys.argv[2] if len(sys.argv)>2 else 'e_counts.tsv'
tsv=[l.rstrip('\n').split('\t') for l in open(R+'/research_notes/NASA record verification/x4_fields_second_check/checks/'+SM)][1:]
out=open(R+'/research_notes/NASA record verification/x4_fields_second_check/checks/'+OUTN,'w')
out.write('osd\tsample\tgroup\ttissue\treads\tnnt_reads\t'+'\t'.join(f'ex{i+1}' for i in range(len(L)))+'\n')
for osd,sample,group,tissue,url,paired in tsv:
    p=f'{E}fq/{osd}.{sample}.fastq.gz.part'
    if not os.path.exists(p): continue
    cnt=collections.Counter(); n=0; hit=0
    for r in reads(p,2_000_000):
        n+=1; e=None
        for i in range(0,len(r)-K+1,3):
            e=idx.get(r[i:i+K])
            if e is not None: break
        if e is not None: cnt[e]+=1; hit+=1
    out.write(f'{osd}\t{sample}\t{group}\t{tissue}\t{n}\t{hit}\t'+'\t'.join(str(cnt[i]) for i in range(len(L)))+'\n'); out.flush()
    print(osd,sample,group,n,hit,flush=True)
