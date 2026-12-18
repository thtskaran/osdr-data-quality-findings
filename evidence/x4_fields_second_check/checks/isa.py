import glob, pandas as pd, os
ROOT='<project>'
def isa_files(n, kind='s'):
    return sorted(glob.glob(f'{ROOT}/data/OSD-{n}/*/{kind}_*.txt')+glob.glob(f'{ROOT}/data/OSD-{n}/{kind}_*.txt'))
def read(n, kind='s'):
    out=[]
    for f in isa_files(n,kind):
        out.append((os.path.basename(f), pd.read_csv(f,sep='\t',dtype=str,keep_default_na=False)))
    return out
