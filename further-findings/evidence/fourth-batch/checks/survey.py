import sys, collections
sys.path.insert(0, "fourth-batch/checks")
from isalib import *
cols = collections.Counter(); ns=0; na=0; withacc=0
for n in studies():
    s,a,i = isa_files(n)
    ns+=len(s); na+=len(a)
    hasacc=False
    for p in a:
        h,b = read_tab(p)
        for c in h:
            cols[c]+=1
        txt=" ".join(" ".join(r) for r in b[:50])
        if ACC.search(txt): hasacc=True
    withacc+=hasacc
print(ns,na,withacc)
for c,k in cols.most_common(60): print(k,c)
