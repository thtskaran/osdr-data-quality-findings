# Read-level identity of EU190 (SRR13535298) vs EU189 (SRR13535296, mouse control). First ~25 MB of R1 (truncated gzip: stop at error).
# Fixed before running: 25-mer exact matches, forward or reverse complement, to
#  human Alu (AluY consensus segments), mouse B1 (B1_Mm consensus segments), and human satellite III (GGAAT)x5 / mouse minor satellite not used.
# Report: fraction of reads with a hit for each, per file. Pass = control (mouse) must show B1 >> Alu; EU190 prediction (claim): Alu >> B1.
import zlib,sys
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
ALU=["GGCCGGGCGCGGTGGCTCACGCCTGTAATCCCAGCACTTTGGGAGGCCGAGGCGGGCGGATCACGAGGTCAGGAGATCGAGACCATCCCGGCTAAAACGGTGAAACCCCGTCTCTACTAAAAATACAAAAAATTAGCCGGGCGTGGTGGCGGGCGCCTGTAGTCCCAGCTACTCGGGAGGCTGAGGCAGGAGAATGGCGTGAACCCGGGAGGCGGAGCTTGCAGTGAGCCGAGATCGCGCCACTGCACTCCAGCCTGGGCGACAGAGCGAGACTCCGTCTCAAAAAAA"]
B1=["GCCGGGCGTGGTGGCGCACGCCTTTAATCCCAGCACTTGGGAGGCAGAGGCAGGCGGATTTCTGAGTTCGAGGCCAGCCTGGTCTACAAAGTGAGTTCCAGGACAGCCAGGGCTACACAGAGAAACCCTGTCTCGAAAAACCAAAAA"]
SAT3="GGAATGGAATGGAATGGAATGGAAT"
K=25
def kmers(seqs):
    S=set()
    for s in seqs:
        for i in range(len(s)-K+1):
            k=s[i:i+K]; S.add(k); S.add(rc(k))
    return S
KA=kmers(ALU); KB=kmers(B1)
# remove shared k-mers so each set is specific
sh=KA&KB; KA-=sh; KB-=sh
print('specific kmers Alu',len(KA),'B1',len(KB),'shared removed',len(sh))
for fn in sys.argv[1:]:
    d=zlib.decompressobj(31); buf=b''
    with open(fn,'rb') as f:
        try:
            while True:
                c=f.read(1<<20)
                if not c: break
                buf+=d.decompress(c)
        except Exception as e: pass
    lines=buf.decode('ascii','ignore').split('\n')
    reads=[lines[i] for i in range(1,len(lines)-1,4)]
    reads=reads[:-1]
    n=len(reads);a=b=s=0
    for r in reads:
        ha=hb=False
        for i in range(0,len(r)-K+1):
            k=r[i:i+K]
            if k in KA: ha=True
            if k in KB: hb=True
        a+=ha;b+=hb
        if SAT3 in r or rc(SAT3) in r: s+=1
    print(fn,'reads',n,'Alu-hit %d (%.3f%%)  B1-hit %d (%.3f%%)  satIII %d (%.3f%%)'%(a,100*a/n,b,100*b/n,s,100*s/n))
