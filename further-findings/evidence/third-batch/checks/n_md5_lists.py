# NASA's own processed-md5 list (GLDS-<g>_*_processed_md5sum_*.tsv) against the md5 of the files NASA serves (our copies of 17 Dec 2026).
import glob, hashlib, os, csv
studies={'OSD-245':'245','OSD-247':'247','OSD-426':'426','OSD-464':'464','OSD-512':'512','OSD-540':'540','OSD-511':'511','OSD-397':'397','OSD-255':'255','OSD-525':'525','OSD-720':'699','OSD-323':'323','OSD-62':'62','OSD-3':'3','OSD-759':'665'}
def md5(p):
    h=hashlib.md5()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()
for osd,g in studies.items():
    d=f'data/{osd}/'
    lst=glob.glob(d+f'GLDS-{g}_*processed_md5sum*.tsv')
    if not lst: print(osd,'no list'); continue
    rows=list(csv.reader(open(lst[0]),delimiter='\t'))[1:]
    seen=0; bad=[]; absent=0
    for r in rows:
        if len(r)<2: continue
        fn,sm=r[-2],r[-1]
        cands=glob.glob(d+f'GLDS-{g}_*{fn}')
        cands=[c for c in cands if os.path.basename(c).endswith(fn)]
        if not cands: absent+=1; continue
        p=min(cands,key=len); seen+=1
        if md5(p)!=sm: bad.append((os.path.basename(p),sm,md5(p)))
    print(osd,'list rows',len(rows),'files found locally',seen,'not local',absent,'md5 mismatches',len(bad))
    for b in bad: print('   MISMATCH',b)
