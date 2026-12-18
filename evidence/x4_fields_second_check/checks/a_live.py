import sys
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
pd.set_option('display.width',250)
for n in [576,525]:
    s=load(n); st=s['studies'][0]
    print(n,'submission',st['submissionDate'],'release',st['publicReleaseDate'])
    df=flat(n)
    print(df.columns.tolist())
    dc=[c for c in df.columns if 'Euthanasia Date' in c]
    print(dc)
    print(df.groupby(['F:Spaceflight']+dc).size())
