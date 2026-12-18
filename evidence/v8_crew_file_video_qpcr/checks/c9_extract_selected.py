import sys, io, json, os
sys.path.insert(0,'<project>/external/verification/v8_crew_file_video_qpcr/pylib')
import h5py, numpy as np
from PIL import Image
B='<project>/external/verification/v8_crew_file_video_qpcr/c/'
os.makedirs(B+'sel',exist_ok=True)
want={'278_05-56-58_5002_feeder_2':[(0,60),(60,150),(150,260),(260,400)],'272_05-54-27_1389_Feeder_1':[(0,30),(30,120),(200,310)],'279_05-43-25_5002_Feeder_2':[(0,60),(60,200)],'282_05-53-12_5002_Feeder_2':[(0,60),(60,200)],'274_06-00-06_5002_Feeder_2':[(0,60)],'277_06-00-13_5002_feeder_2':[(0,60)],'274_18-04-30_1389_Feeder_1.1':[(0,60)]}
done=set()
for part in ['train','val','test']:
    f=h5py.File(B+f'slp/splits.undistorted.seed=0/{part}.pkg.slp','r')
    for i in range(len([k for k in f.keys() if k.startswith('video') and k!='videos_json'])):
        g=f[f'video{i}']; oj=json.loads(g['original_video'].attrs['json']); nm=os.path.basename(oj.get('backend',{}).get('filename') or oj.get('filename'))[:-4]
        if nm not in want: continue
        fns=g['frame_numbers'][:]
        for lo,hi in want[nm]:
            for j,fi in enumerate(fns):
                t=int(fi)/30
                if lo<=t<hi and (nm,lo,hi) not in done:
                    im=Image.open(io.BytesIO(bytes(g['video'][j].astype(np.uint8)))).convert('RGB').resize((320,240)); im.save(B+f'sel/{nm}__t{int(t):04d}s.png'); done.add((nm,lo,hi)); break
print(sorted(os.listdir(B+'sel')))
