"""Step 27: escapee dosage for OSD-720 F38 and OSD-881 F39 (recorded female as Factor Value[Sex], Y-negative, Xist ~male level) vs same-study female peers (Y-neg, Xist high) and male peers."""
import pandas as pd, numpy as np
R=pd.read_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail2.csv')
esc=['Kdm6a','Kdm5c','Eif2s3x','Ddx3x']
for st,smp in [('OSD-720','GSM8394999'),('OSD-881','GSM9055417')]:
    d=R[R.study==st]; x=d[d['sample']==smp].iloc[0]
    f=d[(~d.ypos)&(d.xlog>=4.28)]; m=d[d.ypos]
    print(st,smp,x.source,x.material,'libM %.1f'%(x.libsize/1e6),'Xist %.2f'%x.Xist,'Ys',[round(x[g],2) for g in ['Ddx3y','Eif2s3y','Kdm5d','Uty']])
    print('  n female peers',len(f),'Xist median %.0f'%f.Xist.median(),'; n male peers',len(m),'Xist median %.2f'%m.Xist.median())
    print('  escapee ratio vs XX peers',{g:round(x[g]/f[g].median(),2) for g in esc},' male/XX',{g:round(m[g].median()/f[g].median(),2) for g in esc})
