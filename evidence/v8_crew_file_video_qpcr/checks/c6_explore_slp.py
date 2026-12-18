import sys
sys.path.insert(0,'<project>/external/verification/v8_crew_file_video_qpcr/pylib')
import h5py, json
f=h5py.File('<project>/external/verification/v8_crew_file_video_qpcr/c/slp/splits.undistorted.seed=0/test.pkg.slp','r')
def walk(n,o):
    if isinstance(o,h5py.Dataset): print(n,o.shape,o.dtype,dict(o.attrs) if len(o.attrs)<8 else '...attrs',o.compression)
f.visititems(walk)
print(list(f.keys()))
for k in f.keys():
    if k.startswith('video'):
        g=f[k]
        print(k,list(g.keys()),{a:str(g.attrs[a])[:200] for a in g.attrs})
        if 'video' in g:
            d=g['video']; print(' dataset',d.shape,d.dtype,{a:str(d.attrs[a])[:200] for a in d.attrs})
            print(' first bytes',bytes(d[0][:16]) if d.ndim>1 else bytes(d[0])[:16])
        if 'source_video' in g: print(' source_video',{a:str(g['source_video'].attrs[a])[:300] for a in g['source_video'].attrs}, list(g['source_video'].keys()))
