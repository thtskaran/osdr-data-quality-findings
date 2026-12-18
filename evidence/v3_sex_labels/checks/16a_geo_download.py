"""Step 16a: download GEO series matrix files (and GPL tables) for expression studies that have no usable local table."""
import urllib.request, re, os, time, sys, gzip
UA={'User-Agent':'research-client/1.0 (research@example.org)'}
OUT='external/verification/v3_sex_labels/geo'
os.makedirs(OUT,exist_ok=True)
def get(url,timeout=120):
    req=urllib.request.Request(url,headers=UA)
    return urllib.request.urlopen(req,timeout=timeout).read()
def stub(g):
    n=int(g[3:]); return 'GSE'+str(n//1000)+'nnn'
gses=sys.argv[1:]
for g in gses:
    d=f'{OUT}/{g}'; os.makedirs(d,exist_ok=True)
    base=f'https://ftp.ncbi.nlm.nih.gov/geo/series/{stub(g)}/{g}/matrix/'
    try:
        html=get(base).decode()
    except Exception as e:
        print(g,'LIST FAIL',e); continue
    files=re.findall(r'href="([^"]+series_matrix\.txt\.gz)"',html)
    for f in files:
        p=f'{d}/{f}'
        if os.path.exists(p): continue
        try:
            b=get(base+f,300); open(p,'wb').write(b); print(g,f,len(b))
        except Exception as e: print(g,f,'FAIL',e)
        time.sleep(1)
    time.sleep(1)
