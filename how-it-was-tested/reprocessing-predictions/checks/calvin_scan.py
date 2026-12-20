import numpy as np
b=open('downloads/Flight_t1_tail.CEL','rb').read()
n=1002*1002; c=[]
for o in range(15000,40000):
    a=np.frombuffer(b[o:o+16000],dtype='>f4')
    if np.all(np.isfinite(a)) and a.min()>=1 and a.max()<70000 and 30<np.median(a)<20000 and len(np.unique(a))>1500: c.append(o)
print(c[:10]); 
for o in c[:2]:
    a=np.frombuffer(b[o:o+4*n],dtype='>f4'); print(o,np.isfinite(a).all(),a.min(),np.median(a),a.max(),'rest',len(b)-o-4*n)
