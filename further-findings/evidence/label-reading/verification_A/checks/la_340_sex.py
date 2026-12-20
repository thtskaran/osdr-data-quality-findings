# OSD-340: sex of each sequencing run from Y-linked reads. A read counts if it holds >=1 Y-specific 25-mer
# (CDS of Sry, Ddx3y, Uty, Kdm5d, Eif2s3y, Zfy1, Zfy2 minus any 25-mer in X homolog CDS; 25-mers made of a short repeat unit (<=4 distinct 3-mers) are dropped,
# because the Sry CAG repeat matched 1.4% of reads in a first trial).
# Calls are made per 100,000 reads (rate). Calibration set = the 10 runs whose NASA name equals the archive name (see summary).
import json,zlib,glob,os,csv
R='downloads/'
Y=json.load(open(R+'ymarkers_25mers.json'));K=25
def lowc(k): return len({k[i:i+3] for i in range(len(k)-2)})<=6
Y={k:g for k,g in Y.items() if not lowc(k)}
runs={r['run_accession']:r for r in csv.DictReader(open(R+'osd340/runs.tsv'),delimiter='\t')}
out=open(R+'osd340/sex_counts.tsv','w'); out.write('run\tena_alias\treads\ty_reads\tper100k\n')
for f in sorted(glob.glob(R+'osd340/SRR*_2.part.gz')):
    acc=os.path.basename(f).split('_')[0]
    raw=open(f,'rb').read()
    if len(raw)<1000: continue
    try: txt=zlib.decompressobj(31).decompress(raw).decode('ascii','ignore').split('\n')
    except Exception as e: continue
    n=h=0
    for i in range(1,len(txt)-1,4):
        s=txt[i]
        if len(s)<K: continue
        n+=1
        if any(s[j:j+K] in Y for j in range(len(s)-K+1)): h+=1
    out.write(f"{acc}\t{runs[acc]['sample_alias']}\t{n}\t{h}\t{h/n*1e5:.1f}\n"); out.flush()
