# Live check (19 Dec 2026): download each study's ISA zip from the OSDR file service and compare the sample table (s_*) and assay tables (a_*) with the local copy of 17 Dec.
import urllib.request,json,zipfile,io,glob,time,os,hashlib
H={'User-Agent':'research-client/1.0'}
def get(u):
    time.sleep(0.5); return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
studies=[14]
for n in studies:
    try:
        fl=json.loads(get(f'https://osdr.nasa.gov/osdr/data/osd/files/{n}'))['studies'][f'OSD-{n}']['study_files']
        z=[f for f in fl if f['file_name'].endswith('ISA.zip')]
        if not z: print(n,'no ISA zip in file list'); continue
        upd=z[0]['date_updated']
        b=get('https://osdr.nasa.gov'+z[0]['remote_url'])
        zf=zipfile.ZipFile(io.BytesIO(b)); same=[];diff=[]
        for nm in zf.namelist():
            if os.path.basename(nm).startswith(('s_','a_')):
                loc=glob.glob(f'data/OSD-{n}/*ISA/'+os.path.basename(nm))
                if not loc: diff.append(nm+' (not local)'); continue
                (same if open(loc[0],'rb').read()==zf.read(nm) else diff).append(os.path.basename(nm))
        print(f'OSD-{n}: zip date_updated {upd} ({time.strftime("%Y-%m-%d",time.gmtime(upd)) if upd else "-"}); s_/a_ files identical to local: {len(same)}; different: {diff}')
    except Exception as e: print(n,'error',repr(e)[:120])
