# Organ test on raw reads: exact 31-mer matches to CDS of photosynthesis (leaf) and root-hair / root-specific marker genes.
import zlib, os, glob, random
d='external/verification/x3_samples_second_check/'
K=31
comp=str.maketrans('ACGT','TGCA')
def rc(s): return s.translate(comp)[::-1]
def fa(f): return ''.join(l.strip() for l in open(f) if not l.startswith('>')).upper()
leaf=['AT1G29930','AT1G67090','AT3G01500','AT5G38410','AT2G05100','AT1G29910','AT5G38420','AT1G30380']
root=['AT3G62680','AT1G12040','AT1G12560','AT1G62980','AT5G49270','AT1G54970']
def kmers(genes):
    S=set()
    for g in genes:
        s=fa(d+f'seqs/{g}.cds.txt')
        for t in (s,rc(s)):
            for i in range(len(t)-K+1): S.add(t[i:i+K])
    return S
KL,KR=kmers(leaf),kmers(root); print('k-mers leaf',len(KL),'root',len(KR),'overlap',len(KL&KR))
KL-=KR; KR-=KL&KR
def reads(f,nmax=150000):
    raw=open(f,'rb').read(); dobj=zlib.decompressobj(16+zlib.MAX_WBITS)
    try: data=dobj.decompress(raw)
    except Exception: data=b''
    L=data.decode('ascii','replace').split('\n'); return [L[i+1].upper() for i in range(0,len(L)-3,4)][:nmax]
def score(f):
    R=reads(f); hl=hr=0
    for s in R:
        a=any(s[i:i+K] in KL for i in range(0,len(s)-K+1,4)); b=any(s[i:i+K] in KR for i in range(0,len(s)-K+1,4))
        hl+=a; hr+=b
    return len(R),hl,hr
# two sources of reads: ENA partial (reads/) and NASA partial (x217/)
for src,pat in (('ENA run 1, first ~55k reads','reads/GSM*_1.part.gz'),('NASA GLDS-217 raw R1, first part','x217/*.part.gz')):
    print('\n',src); print('library label (NASA name)\treads\tleaf-marker reads\troot-marker reads\tleaf fraction of marker reads')
    for f in sorted(glob.glob(d+pat)):
        if os.path.getsize(f)<1e5: continue
        n,hl,hr=score(f); print(f'{os.path.basename(f)[:40]:40s}\t{n}\t{hl}\t{hr}\t{hl/max(1,hl+hr):.3f}')
