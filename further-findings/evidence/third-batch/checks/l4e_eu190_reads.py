# OSD-426 EU190 (SRR13535298): composition of the first read pairs (ENA range request, first ~14 MB of R1 and ~0.5 MB of R2).
# EU189 (SRR13535296, a normal library of the same group) could not be read: no control library; stated as a limit.
import zlib, collections
def reads(path):
    d=zlib.decompressobj(31); data=d.decompress(open(path,'rb').read())
    ls=data.split(b'\n'); n=(len(ls)-1)//4
    return [ls[4*i+1].decode() for i in range(n)]
for mate in (1,2):
    r=reads(f'downloads/SRR13535298_{mate}.part.gz'); n=len(r)
    smart=sum('GTATCAACGCAGAGTAC' in x for x in r)/n
    polyT=sum(x.count('T'*15)>0 for x in r)/n
    adapt=sum('AGATCGGAAGAGC' in x for x in r)/n
    gc=sum(x.count('G')+x.count('C') for x in r)/sum(len(x) for x in r)
    k=collections.Counter(x[:25] for x in r); top=k.most_common(3)
    print(f'SRR13535298 R{mate}: reads {n}, length {len(r[0])}, GC {gc:.3f}, containing SMART primer GTATCAACGCAGAGTAC {smart:.3f}, containing T x15 {polyT:.3f}, Illumina adapter AGATCGGAAGAGC {adapt:.3f}, distinct 25-mer starts {len(k)} ({len(k)/n:.2f}), top starts {top}')
# species-diagnostic repeat motifs (exact substring counts, first 183,000 read-1 sequences)
r=reads('downloads/SRR13535298_1.part.gz'); n=len(r)
mot={'human Alu (GGCTGAGGCAGGAGAATCGC)':'GGCTGAGGCAGGAGAATCGC','human Alu (CCTGTAATCCCAGCACTTTGGGAGG)':'CCTGTAATCCCAGCACTTTGGGAGG','human satellite III (GGAATGGAATGGAATGGAAT)':'GGAATGGAATGGAATGGAAT',
     'mouse B1 (GGCAGAGGCAGGCGGATTTC)':'GGCAGAGGCAGGCGGATTTC','mouse B1 (GCCGGGCGTGGTGGCGCACG)':'GCCGGGCGTGGTGGCGCACG','mouse major satellite (GAAAATGAGAAATACACAC)':'GAAAATGAGAAATACACAC','mouse minor satellite (ACATTCGTTGGAAACGGGA)':'ACATTCGTTGGAAACGGGA'}
rc=lambda s: s[::-1].translate(str.maketrans('ACGT','TGCA'))
for k,m in mot.items():
    c=sum((m in x) or (rc(m) in x) for x in r); print(f'{k}: {c} reads ({100*c/n:.3f}%)')
