import hashlib, glob, os, re, zipfile, tarfile, gzip, io, collections
d='external/verification/x3_samples_second_check/xf/dl/'
def md5(b): return hashlib.md5(b).hexdigest()
def fmd5(f):
    h=hashlib.md5()
    with open(f,'rb') as fh:
        for c in iter(lambda: fh.read(1<<20),b''): h.update(c)
    return h.hexdigest()
def gsm(n): 
    m=re.search(r'(GSM\d+)',n); return m.group(1) if m else None
# --- 147 vs 205 (CEL.gz) and 14 vs 15 (CEL)
for a,b,label in (('OSD-147','OSD-205','147/205'),('OSD-14','OSD-15','14/15')):
    A={gsm(os.path.basename(f)):f for f in glob.glob(d+a+'.*') if gsm(f)}; B={gsm(os.path.basename(f)):f for f in glob.glob(d+b+'.*') if gsm(f)}
    sh=sorted(set(A)&set(B)); same=0
    for g in sh:
        e=fmd5(A[g])==fmd5(B[g]); same+=e
    print(label,'shared GSM files downloaded:',len(sh),'byte-identical:',same)
# --- 55 (zip) vs 128 (tar)
z=zipfile.ZipFile(glob.glob(d+'OSD-55.*zip')[0]); t=tarfile.open(glob.glob(d+'OSD-128.*RAW.tar')[0])
Z={gsm(i.filename):(i.filename,md5(z.read(i))) for i in z.infolist() if not i.is_dir()}
T={}
for m in t.getmembers():
    if m.isfile():
        data=t.extractfile(m).read(); name=m.name
        if name.endswith('.gz'): data=gzip.decompress(data); name=name[:-3]
        T[gsm(name)]=(name,md5(data))
print('\n55 zip members',len(Z),'sample members:',list(Z.items())[:2]); print('128 tar members',len(T),list(T.items())[:2])
sh=sorted(set(Z)&set(T)); print('shared GSM in both archives:',len(sh),'byte-identical (after gunzip):',sum(Z[g][1]==T[g][1] for g in sh))
print('GSMs in 55 zip not in 128 tar:',len(set(Z)-set(T)))
# --- 56 (zip) vs 129 (txt.gz files)
z=zipfile.ZipFile(glob.glob(d+'OSD-56.*zip')[0])
Z={}
for i in z.infolist():
    if i.is_dir(): continue
    data=z.read(i); nm=i.filename
    if nm.endswith('.gz'): data=gzip.decompress(data)
    Z[gsm(nm)]=(nm,len(data),md5(data))
B={}
for f in glob.glob(d+'OSD-129.*txt.gz'):
    data=gzip.open(f).read(); B[gsm(f)]=(os.path.basename(f),len(data),md5(data))
print('\n56 zip members',len(Z),list(Z.items())[:2]); print('129 files',len(B))
sh=sorted(set(Z)&set(B)); print('shared GSM:',len(sh),sh,' identical content:',sum(Z[g][2]==B[g][2] for g in sh))
for g in sh:
    if Z[g][2]!=B[g][2]: print('  differs',g,Z[g][:2],B[g][:2])
