import sys,glob,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import os
# find all studies with 'Euthanasia Date' col, and RR23 in text
res=[]
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=d.split('-')[-1]
    for fn,df in read(n,'s'):
        cols=[c for c in df.columns if 'Euthanasia Date' in c]
        if cols:
            txt=open(isa_files(n,'i')[0]).read() if isa_files(n,'i') else ''
            if 'RR-23' in txt or 'RR23' in txt or 'Rodent Research 23' in txt or 'RR-23' in fn:
                print(n,fn,cols)
                for c in cols:
                    print(df.groupby([c]).size().to_dict())
