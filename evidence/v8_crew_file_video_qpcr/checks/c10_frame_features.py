# Richer per-frame features for the embedded labelled frames (all three packages).
import sys, io, json, os
sys.path.insert(0,'<project>/external/verification/v8_crew_file_video_qpcr/pylib')
import h5py, numpy as np, pandas as pd
from PIL import Image
B='<project>/external/verification/v8_crew_file_video_qpcr/c/'
rows=[]
for part in ['test','val','train']:
    f=h5py.File(B+f'slp/splits.undistorted.seed=0/{part}.pkg.slp','r')
    n=len(json.loads(f['videos_json'][0]) and f['videos_json'][:])
    for i in range(n):
        g=f.get(f'video{i}')
        if g is None: continue
        oj=json.loads(g['original_video'].attrs['json']); name=os.path.basename(oj.get('backend',{}).get('filename') or oj.get('filename'))[:-4]
        fns=g['frame_numbers'][:]; d=g['video']
        for j,fi in enumerate(fns):
            im=Image.open(io.BytesIO(bytes(d[j].astype(np.uint8)))).convert('RGB').resize((160,120))
            a=np.asarray(im).astype(float); gray=a.mean(axis=2); valid=gray>2   # mask the black corners
            gv=gray[valid]; sp=(a.max(axis=2)-a.min(axis=2))[valid]
            rb=(a[...,0]-a[...,2])[valid]
            rows.append(dict(part=part,name=name,frame=int(fi),t=int(fi)/30,mean=gv.mean(),std=gv.std(),p10=np.percentile(gv,10),p50=np.percentile(gv,50),p90=np.percentile(gv,90),p99=np.percentile(gv,99),frac_gt80=(gv>80).mean(),frac_lt10=(gv<10).mean(),spread=sp.mean(),fsp10=(sp>10).mean(),rmb=rb.mean(),brmean=a[...,2][valid].mean(),rmean=a[...,0][valid].mean()))
df=pd.DataFrame(rows); df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c10_frame_features.csv',index=False); print(len(df))
