import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from isalib import *
n=int(sys.argv[1]); pat=re.compile(sys.argv[2]); cut=int(sys.argv[3]) if len(sys.argv)>3 else 60
S,A=load_study(n)
for f,h,b in S:
    keep=[k for k,c in enumerate(h) if c in("Source Name","Sample Name") or c.startswith("Comment") and "Original" in c or c.startswith("Factor")]
    for r in b:
        if pat.search(" ".join(r)): print("S",[r[k][:cut] for k in keep])
for f,h,b in A:
    keep=[k for k,c in enumerate(h) if c in ID_COLS+("Sample Name",)]
    for r in b:
        if pat.search(" ".join(r[k] for k in keep)): print("A",f[:30],[r[k][:cut] for k in keep])
