# B102: sex of 8 libraries from reads. Panel fixed before running:
#  female marker Xist; male markers Ddx3y, Eif2s3y, Kdm5d; reference genes Rps4x, Actb.
#  25-mer exact matching (both strands) of read vs canonical cDNA of each gene; first 400,000 reads of each library.
#  Call: MALE if Y_reads>=10 and Xist_reads < Y_reads ; FEMALE if Xist_reads>=10 and Y_reads<=2 ; else UNCLEAR.
import gzip, glob, os
D='downloads/'
K=25
def rc(s):
    return s[::-1].translate(str.maketrans('ACGTN','TGCAN'))
sets={}
for f in glob.glob(D+'*.fa'):
    g=os.path.basename(f)[:-3]
    seq=''.join(l.strip() for l in open(f) if not l.startswith('>')).upper()
    ks=set()
    for i in range(len(seq)-K+1):
        ks.add(seq[i:i+K]); ks.add(rc(seq[i:i+K]))
    sets[g]=ks
# k-mers shared between genes are dropped (paralogs)
allk={}
for g,ks in sets.items():
    for k in ks: allk.setdefault(k,set()).add(g)
uniq={g:{k for k in ks if len(allk[k])==1} for g,ks in sets.items()}
rows=[]
for fq in sorted(glob.glob(D+'*.fastq.gz')):
    cnt={g:0 for g in uniq}; n=0
    with gzip.open(fq,'rt') as fh:
        while n<400000:
            h=fh.readline()
            if not h: break
            s=fh.readline().strip(); fh.readline(); fh.readline(); n+=1
            hit=set()
            for i in range(0,len(s)-K+1,3):
                kk=s[i:i+K]
                if kk in allk:
                    for g in allk[kk]:
                        if len(allk[kk])==1: hit.add(g)
            for g in hit: cnt[g]+=1
    y=cnt['Ddx3y']+cnt['Eif2s3y']+cnt['Kdm5d']; x=cnt['Xist']
    call='MALE' if (y>=10 and x<y) else ('FEMALE' if (x>=10 and y<=2) else 'UNCLEAR')
    rows.append((os.path.basename(fq)[:-9],n,x,y,cnt['Ddx3y'],cnt['Eif2s3y'],cnt['Kdm5d'],cnt['Rps4x'],cnt['Actb'],call))
print('run\treads\tXist\tY_sum\tDdx3y\tEif2s3y\tKdm5d\tRps4x\tActb\tcall')
for r in rows: print('\t'.join(map(str,r)))
