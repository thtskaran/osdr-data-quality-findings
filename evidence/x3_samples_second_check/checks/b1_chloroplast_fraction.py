# Organ test for whole-genome bisulfite reads: fraction of reads whose bisulfite-converted 25-mers match the chloroplast genome
# (leaf tissue is rich in chloroplast DNA, roots are not).  Controls: samples whose organ is given consistently by title, GEO tissue and NASA table.
import gzip, zlib, glob, os, sys
d='external/verification/x3_samples_second_check/'
K=25
def read_fa(f):
    return ''.join(l.strip() for l in open(f) if not l.startswith('>')).upper()
chrc=read_fa(d+'seqs/ChrC_NC_000932.fa')
comp=str.maketrans('ACGT','TGCA')
def rc(s): return s.translate(comp)[::-1]
def ct(s): return s.replace('C','T')
kset=set()
for strand in (chrc,rc(chrc)):
    c=ct(strand)
    for i in range(len(c)-K+1): kset.add(c[i:i+K])
print('chloroplast converted k-mers',len(kset))
def reads(f,nmax=100000):
    raw=open(f,'rb').read(); dobj=zlib.decompressobj(16+zlib.MAX_WBITS)
    try: data=dobj.decompress(raw)
    except Exception: data=b''
    L=data.decode('ascii','replace').split('\n'); out=[]
    for i in range(0,len(L)-3,4):
        out.append(L[i+1]); 
        if len(out)>=nmax: break
    return out
meta={'GSM3330758':('Flight Col-0 Leaves','leaf'),'GSM3330759':('Flight Col-0 Leaves','leaf'),'GSM3330766':('Ground Col-0 Leaves','leaf'),'GSM3330767':('Ground Col-0 Leaves','leaf'),'GSM3330774':('Flight elp2-5 Leaves','leaf'),
      'GSM3330762':('Flight Col-0 Roots','root'),'GSM3330763':('Flight Col-0 Roots','root'),'GSM3330786':('Ground elp2-5 Roots','root'),
      'GSM3330770':('Ground Col-0 Roots (NASA says leaf)','TEST'),'GSM3330771':('Ground Col-0 Roots (NASA says leaf)','TEST'),'GSM3330772':('Ground Col-0 Roots (NASA says leaf)','TEST'),'GSM3330773':('Ground Col-0 Roots (NASA says leaf)','TEST')}
# negative-control: random shuffled reads (dinucleotide-agnostic shuffle) estimate false-positive rate
import random
random.seed(1)
print('sample\tdescription\tcontrol-organ\treads\tchloroplast-matching reads\tpercent')
for g in sorted(meta):
    f=d+f'x416/{g}.part.gz'
    if not os.path.exists(f) or os.path.getsize(f)<100000: print(g,'no data'); continue
    R=reads(f); n=0; hit=0; shuf=0
    for s in R:
        if len(s)<K+10: continue
        n+=1
        c=ct(s.upper())
        # test 6 positions
        pos=range(0,len(c)-K+1,12)
        if any(c[i:i+K] in kset for i in pos): hit+=1
        l=list(s); random.shuffle(l); c2=ct(''.join(l).upper())
        if any(c2[i:i+K] in kset for i in range(0,len(c2)-K+1,12)): shuf+=1
    print(f'{g}\t{meta[g][0]}\t{meta[g][1]}\t{n}\t{hit}\t{100*hit/n:.2f}%  (shuffled-read false-positive {100*shuf/n:.3f}%)')
