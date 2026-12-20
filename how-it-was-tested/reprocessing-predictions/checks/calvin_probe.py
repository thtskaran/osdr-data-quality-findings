import numpy as np, pandas as pd, os
from scipy import stats
D='downloads/'
f=D+'Flight_t1_tail.CEL'; b=open(f,'rb').read(); n=1002*1002
print(len(b))
p=pd.read_csv('data/OSD-61/GLDS-61_array_normalized_intensities_probe_GLmicroarray.csv',usecols=lambda c: c in('ProbesetID','ProbeID') or c.startswith('Mmus'))
print(p.ProbeID.min(),p.ProbeID.max(),len(p))
idx=p.ProbeID.values.astype(int)
for tail in (n*4*2+n*2, ):
    off=len(b)-tail
    a=np.frombuffer(b[off:off+n*4],dtype='>f4'); print('off',off,a[:5],a.min(),a.max())
    for sh in (-1,0):
        v=np.log2(a[idx+sh]+1)
        print(sh,[ (c.split('SKN_')[1],round(stats.spearmanr(v,p[c])[0],4)) for c in p.columns if c.startswith('Mmus')])
