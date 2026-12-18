# List members of a remote zip using HTTP range requests only (no full download).
import sys, io, zipfile, urllib.request, urllib.parse, json
name=sys.argv[1]; study=sys.argv[2]
url=f'https://osdr.nasa.gov/geode-py/ws/studies/{study}/download?source=datamanager&file='+urllib.parse.quote(name)
req=urllib.request.Request(url,headers={'User-Agent':'generic-client research@example.org'})
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k): return None
op=urllib.request.build_opener(NoRedir)
try: op.open(req)
except urllib.error.HTTPError as e:
    loc=e.headers['Location']
print('resolved ok:',loc[:80])
class HF(io.RawIOBase):
    def __init__(s,u):
        r=urllib.request.Request(u,headers={'Range':'bytes=0-0','User-Agent':'generic-client research@example.org'})
        h=urllib.request.urlopen(r); s.size=int(h.headers['Content-Range'].split('/')[1]); s.pos=0; s.u=u
    def seekable(s): return True
    def tell(s): return s.pos
    def seek(s,o,w=0):
        s.pos=o if w==0 else s.pos+o if w==1 else s.size+o; return s.pos
    def readable(s): return True
    def read(s,n=-1):
        if n<0: n=s.size-s.pos
        if n==0 or s.pos>=s.size: return b''
        e=min(s.pos+n,s.size)-1
        r=urllib.request.Request(s.u,headers={'Range':f'bytes={s.pos}-{e}','User-Agent':'generic-client research@example.org'})
        d=urllib.request.urlopen(r).read(); s.pos+=len(d); return d
    def readinto(s,b):
        d=s.read(len(b)); b[:len(d)]=d; return len(d)
f=HF(loc); z=zipfile.ZipFile(io.BufferedReader(f,buffer_size=1<<16))
tot=0
for i in z.infolist():
    print(i.file_size,i.compress_size,i.filename); tot+=i.file_size
print('members',len(z.infolist()),'total uncompressed',tot)
