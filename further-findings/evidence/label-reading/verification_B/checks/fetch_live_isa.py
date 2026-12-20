# Download the live ISA zip of each study via the live file list (client research-client/1.0, <=3 requests/s). Output: downloads
import json,sys,time,urllib.request,os
OUT='downloads/'
os.makedirs(OUT,exist_ok=True)
H={'User-Agent':'research-client/1.0'}
def get(u):
    time.sleep(0.4)
    return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120).read()
log=open(OUT+'log.tsv','a')
for n in sys.argv[1:]:
    try:
        d=json.loads(get(f'https://osdr.nasa.gov/osdr/data/osd/files/{n}'))
        fs=d['studies'][f'OSD-{n}']['study_files']
        isa=[f for f in fs if f['file_name'].endswith('ISA.zip')]
        if not isa: log.write(f'{n}\tno ISA zip\n'); continue
        f=isa[0]
        b=get('https://osdr.nasa.gov'+f['remote_url'])
        open(OUT+f'OSD-{n}.zip','wb').write(b)
        log.write(f"{n}\t{f['file_name']}\t{f['date_updated']}\t{time.strftime('%Y-%m-%d',time.gmtime(f['date_updated']))}\t{len(b)}\n"); log.flush()
    except Exception as e:
        log.write(f'{n}\tERR {e}\n'); log.flush()
