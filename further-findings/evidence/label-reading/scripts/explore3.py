import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
c = collections.Counter(); hdr = collections.Counter(); nos=[]
for n in studies():
    S, A = load_study(n)
    if not S: nos.append(n)
    for f, h, b in S:
        sc = col(h, "Sample Name"); 
        for k, x in enumerate(h):
            if x == "Characteristics[Organism]":
                for v in {r[k] for r in b}: c[v] += 1
        for x in h:
            if x.startswith(("Factor Value","Characteristics")): hdr[x] += 1
print(nos)
for k, v in sorted(c.items()): print(v, k)
print(len(hdr)); print([ (k,v) for k,v in hdr.most_common(60)])
