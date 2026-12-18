import sys,glob,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
# 1. the focal studies
for n in [758,759,1003]:
    for fn,df in read(n,'s'):
        fc=[c for c in df.columns if c.startswith('Factor')]
        print(n,fn,len(df),fc)
        print(df.groupby(fc).size().to_string())
# 2. scan all studies for factor values/params with 0.6[0-9]G or other fractions of G
pat=re.compile(r'(?<![\d.])0?\.\d+\s*[gG]\b')
hits={}
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=int(d.split('-')[-1])
    for kind in ['s','a']:
        for f in isa_files(n,kind):
            t=open(f,encoding='utf-8-sig',errors='replace').read()
            for m in set(pat.findall(t)): hits.setdefault(n,set()).add(m.strip())
for n,v in sorted(hits.items()): print(n,sorted(v))
# 3. investigation text hits for "0.66" / "0.67" / "two-thirds" / "2/3"
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=int(d.split('-')[-1])
    for f in isa_files(n,'i'):
        t=open(f,encoding='utf-8-sig',errors='replace').read()
        m=sorted(set(re.findall(r'0\.6[0-9]+\s*(?:g|G|x)?\b|two[- ]thirds|2/3',t)))
        if m: print('inv',n,m)
