import sys; sys.path.insert(0, "label-reading/scripts")
from common import *
tot = collections.Counter(); st = {}
for n in studies():
    sa = sample_accessions(n)
    c = collections.Counter()
    for sn, d in sa.items():
        fams = {FAMILY[acc_type(a)] for a in d}
        for f in fams: c[f] += 1
    st[n] = (len(sa), dict(c))
    for k, v in c.items(): tot[k] += 1
print(tot)
print(sum(1 for n in st if st[n][1]))
import json; json.dump(st, open("st.json","w"))
