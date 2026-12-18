import sys,glob
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250)
for n in [457,690]:
  for fn,df in read(n,'s'):
    print(n,fn,len(df))
    for c in df.columns:
        if 'Strain' in c or 'Genotype' in c or 'Animal Source' in c or 'Material' in c or c.startswith('Factor'):
            print(c, df[c].value_counts().to_dict())
# all studies mentioning MHU
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=d.split('-')[-1]
    f=isa_files(n,'i')
    if not f: continue
    t=open(f[0]).read()
    if 'MHU' in t:
        import re
        title=re.search(r'Study Title\t([^\t\n]*)',t).group(1)
        strains=set()
        for fn,df in read(n,'s'):
            for c in df.columns:
                if 'Strain' in c and not c.startswith('Term'): strains|=set(df[c])
        m=re.findall(r'C57BL/6[A-Za-z]*',t)
        print(n,title[:90],'| strain field:',strains,'| text:',set(m))
