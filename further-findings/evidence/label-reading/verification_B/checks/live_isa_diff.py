# Compare every text file of each live ISA zip (downloaded 19 Dec 2026) with the local copy (17 Dec 2026): identical or not; lines differing.
import zipfile,glob,os,sys,difflib
R=''
rows=[]
for z in sorted(glob.glob(R+'downloads/OSD-*.zip'),key=lambda p:int(p.split('OSD-')[-1][:-4])):
    n=z.split('OSD-')[-1][:-4]
    zf=zipfile.ZipFile(z)
    loc=glob.glob(R+f'data/OSD-{n}/*ISA*')
    res=[]
    for name in zf.namelist():
        base=os.path.basename(name)
        if not base.endswith('.txt'): continue
        cand=[p for d in loc for p in glob.glob(d+'/'+base)]
        live=zf.read(name).decode('utf-8','replace')
        if not cand: res.append((base,'no local copy')); continue
        lo=open(cand[0],encoding='utf-8',errors='replace').read()
        if lo==live: res.append((base,'identical'))
        else:
            d=sum(1 for l in difflib.unified_diff(lo.splitlines(),live.splitlines(),lineterm='',n=0) if l[:1] in '+-' and l[:3] not in ('+++','---'))
            res.append((base,f'DIFFERS ({d} changed lines)'))
    print(f'OSD-{n}:',res)
