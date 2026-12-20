# OSD-340 sex of each sequencing run by X:autosome dosage. A read counts for class X (or A) if it holds >=1 25-mer of 400 random X-linked (or chr2) CDS (see xa_build2.py).
# Whole-exome capture is similar for both classes, so ratio R = X reads / autosome reads is ~1.0 in females (XX) and ~0.5 in males (XY).
# Pre-stated rule: R >= 0.75 female, R < 0.75 male; calls only for runs with >= 300 reads in the autosome class (binomial noise +-6%). Calibration: runs where NASA's animal = ENA's animal.
import json,zlib,glob,os,csv,math
R_='downloads/'
d=json.load(open(R_+'xa_kmers.json')); K=25
X=set(d['X']); A=set(d['A'])
runs={r['run_accession']:r for r in csv.DictReader(open(R_+'osd340/runs.tsv'),delimiter='\t')}
fs={}
for f in sorted(glob.glob(R_+'osd340/SRR*_2.part.gz')): fs[os.path.basename(f).split('_')[0]]=f
for f in sorted(glob.glob(R_+'osd340/SRR*_2.p2.gz')): fs[os.path.basename(f).split('_')[0]]=f
out=open(R_+'osd340/xa_counts.tsv','w'); out.write('run\tena_alias\treads\tX_reads\tA_reads\tratio_X_over_A\n')
for acc,f in fs.items():
    raw=open(f,'rb').read()
    if len(raw)<1000: continue
    try: txt=zlib.decompressobj(31).decompress(raw).decode('ascii','ignore').split('\n')
    except Exception: continue
    n=x=a=0
    for i in range(1,len(txt)-1,4):
        s=txt[i]
        if len(s)<K: continue
        n+=1
        hx=ha=False
        for j in range(len(s)-K+1):
            k=s[j:j+K]
            if k in X: hx=True
            elif k in A: ha=True
        x+=hx; a+=ha
    out.write(f"{acc}\t{runs[acc]['sample_alias']}\t{n}\t{x}\t{a}\t{(x/a if a else float('nan')):.3f}\n"); out.flush()
