"""Step 19: exact 31-mer counting of marker transcripts in the first reads of a FASTQ(.gz, possibly truncated).
Y-specific k-mers = k-mers of Ddx3y/Eif2s3y/Kdm5d/Uty/Zfy1 cDNAs absent from X paralogs (Ddx3x,Kdm6a,Kdm5c,Eif2s3x) and from Xist.
Reports reads per marker and, for Y reads, the index barcode in the header (to tell own-library reads from index-hopped reads)."""
import sys, gzip, zlib, collections, glob
K=31
def rc(s): return s[::-1].translate(str.maketrans('ACGT','TGCA'))
def load(names):
    S={}
    for n in names:
        km=set(); name=None; seq=[]
        for l in open(f'external/verification/v3_sex_labels/reads/tx_{n}.fa'):
            if l.startswith('>'):
                if seq:
                    s=''.join(seq).upper()
                    for i in range(len(s)-K+1): km.add(s[i:i+K])
                seq=[]
            else: seq.append(l.strip())
        s=''.join(seq).upper()
        for i in range(len(s)-K+1): km.add(s[i:i+K])
        S[n]=km
    return S
Y=['Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1']; X=['Ddx3x','Kdm6a','Kdm5c','Eif2s3x']
S=load(Y+X+['Xist'])
xs=set().union(*[S[n] for n in X+['Xist']]); 
spec={n:S[n]-xs for n in Y}
xist=S['Xist']-set().union(*[S[n] for n in Y+X])
fq=sys.argv[1]; maxreads=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
d=zlib.decompressobj(31); buf=b''; nread=0
cnt=collections.Counter(); bc=collections.defaultdict(collections.Counter); allbc=collections.Counter()
def reads():
    global buf
    with open(fq,'rb') as fh:
        rest=b''
        while True:
            c=fh.read(1<<20)
            if not c: break
            try: t=d.decompress(c)
            except zlib.error: break
            rest+=t; lines=rest.split(b'\n'); rest=lines.pop()
            for i in range(0,len(lines)-3,4): yield lines[i].decode(),lines[i+1].decode()
            # keep leftover partial record
            n=len(lines)%4
            if n: rest=b'\n'.join(lines[-n:])+b'\n'+rest; 
for h,s in reads():
    nread+=1
    if nread>maxreads: break
    b=h.split(':')[-1].split()[-1] if ':' in h else ''
    allbc[b]+=1
    r=rc(s)
    ks={s[i:i+K] for i in range(len(s)-K+1)}|{r[i:i+K] for i in range(len(s)-K+1)}
    for n in Y:
        if ks&spec[n]: cnt[n]+=1; bc[n][b]+=1
    if ks&xist: cnt['Xist']+=1
print('file',fq,'reads parsed',nread)
print('top barcodes overall',allbc.most_common(4),'distinct',len(allbc))
for n in Y+['Xist']: print(n,'reads',cnt[n],'per million',round(cnt[n]/nread*1e6,1))
tot=collections.Counter()
for n in Y:
    for b,c in bc[n].items(): tot[b]+=c
print('barcodes of Y-specific reads:',tot.most_common(8))
