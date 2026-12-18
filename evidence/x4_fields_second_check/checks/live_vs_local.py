import glob,hashlib,os,re
ROOT='<project>'; E=ROOT+'/external/verification/x4_fields_second_check/isa'
def h(p): return hashlib.md5(open(p,'rb').read()).hexdigest()
for d in sorted(glob.glob(E+'/*'),key=lambda p:int(os.path.basename(p))):
    n=os.path.basename(d)
    for f in sorted(glob.glob(d+'/[sai]_*.txt')):
        b=os.path.basename(f)
        loc=glob.glob(f'{ROOT}/data/OSD-{n}/*/{b}')+glob.glob(f'{ROOT}/data/OSD-{n}/{b}')
        if not loc: print(n,b,'no local counterpart'); continue
        print(n,b[:50],'IDENTICAL' if h(f)==h(loc[0]) else 'DIFFERENT')
