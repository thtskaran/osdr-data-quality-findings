# NEW side-check: samples with an identical full count vector WITHIN one study (and zero-total vectors excluded)
import numpy as np,pandas as pd,collections
D='external/verification/v5_duplicates/panels/'
idx=pd.read_csv(D+'rna_index.tsv',sep='\t')
for r in idx.itertuples():
    t=dict(np.load(D+r.npz,allow_pickle=True))
    d=collections.defaultdict(list)
    for s,f,tot in zip(t['samples'],t['fp'],t['tot']):
        if tot>0: d[f].append(s)
    for f,l in d.items():
        if len(l)>1: print(r.study,r.table[-60:],l)
print("done")
