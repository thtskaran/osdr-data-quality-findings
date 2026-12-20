# OSD-340: second Y-read count, using only Ddx3y, Kdm5d, Eif2s3y, Zfy1/2 k-mers (Sry and Uty excluded: they matched females).
import json,zlib,glob,os,csv
R='downloads/'
Y=json.load(open(R+'ymarkers_25mers.json'));K=25
def lowc(k): return len({k[i:i+3] for i in range(len(k)-2)})<=6
Y={k:g for k,g in Y.items() if g in('Ddx3y','Kdm5d','Eif2s3y','Zfy1','Zfy2') and not lowc(k)}
runs={r['run_accession']:r for r in csv.DictReader(open(R+'osd340/runs.tsv'),delimiter='\t')}
out=open(R+'osd340/y2_counts.tsv','w'); out.write('run\tena_alias\tfile\treads\ty_reads\tper100k\n')
fs=sorted(glob.glob(R+'osd340/SRR*_2.p2.gz'))
done={os.path.basename(f).split('_')[0] for f in fs}
fs+= [f for f in sorted(glob.glob(R+'osd340/SRR*_2.part.gz')) if os.path.basename(f).split('_')[0] not in done]
for f in fs:
    acc=os.path.basename(f).split('_')[0]; raw=open(f,'rb').read()
    if len(raw)<1000: continue
    try: txt=zlib.decompressobj(31).decompress(raw).decode('ascii','ignore').split('\n')
    except Exception: continue
    n=h=0
    for i in range(1,len(txt)-1,4):
        s=txt[i]
        if len(s)<K: continue
        n+=1
        if any(s[j:j+K] in Y for j in range(len(s)-K+1)): h+=1
    out.write(f"{acc}\t{runs[acc]['sample_alias']}\t{os.path.basename(f)}\t{n}\t{h}\t{h/n*1e5:.1f}\n"); out.flush()
