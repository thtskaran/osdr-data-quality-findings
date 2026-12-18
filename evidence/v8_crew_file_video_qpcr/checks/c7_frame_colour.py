# Decode every embedded labelled frame of the SLEAP packages; per frame: video name, frame index, time into clip,
# mean brightness, colourfulness (mean max-min over channels), fraction of pixels with channel spread > 10.
import sys, io, json, os
sys.path.insert(0,'<project>/external/verification/v8_crew_file_video_qpcr/pylib')
import h5py, numpy as np
from PIL import Image
B='<project>/external/verification/v8_crew_file_video_qpcr/c/'
rows=[]
for part in ['test','val','train']:
    f=h5py.File(B+f'slp/splits.undistorted.seed=0/{part}.pkg.slp','r')
    vj=[json.loads(x) for x in f['videos_json'][:]]
    for i,v in enumerate(vj):
        g=f.get(f'video{i}')
        if g is None: continue
        oj=json.loads(g['original_video'].attrs['json'])
        name=os.path.basename(oj.get('backend',{}).get('filename') or oj.get('filename'))
        fns=g['frame_numbers'][:]; d=g['video']; chans=int(d.attrs['channels'])
        for j,fi in enumerate(fns):
            raw=bytes(d[j].astype(np.uint8))
            im=Image.open(io.BytesIO(raw)); a=np.asarray(im.convert('RGB')).astype(int)
            spread=a.max(axis=2)-a.min(axis=2)
            rows.append((part,i,name,int(fi),round(int(fi)/30,1),chans,a.mean(),spread.mean(),(spread>10).mean()))
            if len(rows)%200==0: print(len(rows),flush=True)
            # save a thumbnail of the first labelled frame of each video per part
            if j==0:
                os.makedirs(B+'frames',exist_ok=True)
                im.convert('RGB').resize((320,240)).save(B+f'frames/{part}_{i}_{name[:-4]}_f{int(fi)}.png')
import pandas as pd
df=pd.DataFrame(rows,columns=['part','vid','name','frame','t_in_clip_s','channels','mean_brightness','mean_spread','frac_spread_gt10'])
df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c7_frame_colour.csv',index=False)
pd.set_option('display.width',250,'display.max_rows',500)
g=df.groupby('name').agg(n=('frame','size'),channels=('channels','first'),bright=('mean_brightness','mean'),spread=('mean_spread','mean'),fsp=('frac_spread_gt10','mean'),tmin=('t_in_clip_s','min'),tmax=('t_in_clip_s','max'))
print(g.round(3).to_string())
