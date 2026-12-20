import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from isalib import *
n=int(sys.argv[1]); maxr=int(sys.argv[2]) if len(sys.argv)>2 else 12
S,A=load_study(n)
for f,h,b in S:
    print("== S",f,len(b))
    keep=[k for k,c in enumerate(h) if c in("Source Name","Sample Name") or c.startswith("Comment") or c.startswith("Factor Value")]
    print([h[k] for k in keep])
    for r in b[:maxr]: print([r[k][:40] for k in keep])
for f,h,b in A:
    print("== A",f,len(b))
    keep=[k for k,c in enumerate(h) if (c in ID_COLS+("Sample Name",) or c.startswith("Comment"))]
    print([h[k] for k in keep])
    for r in b[:maxr]: print([r[k][:48] for k in keep])
