"""Step 26: medians of escapee ratios (XO-like animals vs same-study same-tissue XX peers); OSD-419 gastrocnemius vs other studies' female/male gastrocnemius."""
import pandas as pd, numpy as np
t=pd.read_csv('external/verification/v3_sex_labels/xo_escapee_dosage.csv')
core=t[~t.study.isin(['OSD-561','OSD-562','OSD-580'])]
cols=['Kdm6a_ratio_vs_XX','Kdm5c_ratio_vs_XX','Eif2s3x_ratio_vs_XX','Ddx3x_ratio_vs_XX']
print('XO-candidate samples (n=%d, animals=%d)'%(len(core),core.source.nunique())); print(core[cols].median().round(2).to_string()); print(core[cols].quantile([.25,.75]).round(2).to_string())
print('per animal median across tissues:'); print(core.groupby('source')[cols].median().round(2).to_string())
R=pd.read_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail2.csv')
g=R[R.material.str.contains('gastrocnemius',case=False,na=False)]
a=g[g.study=='OSD-419']; oth=g[g.study!='OSD-419']
f=oth[(~oth.ypos)&(oth.xlog>=4.28)]; m=oth[oth.ypos]
print('\nOSD-419 (n=%d): Xist CPM median %.1f range %.1f-%.1f; Y genes max %.2f'%(len(a),a.Xist.median(),a.Xist.min(),a.Xist.max(),a[['Ddx3y','Eif2s3y','Kdm5d','Uty']].max().max()))
print('other gastrocnemius females n=%d Xist median %.1f (min %.1f); males n=%d Xist median %.2f (max %.2f)'%(len(f),f.Xist.median(),f.Xist.min(),len(m),m.Xist.median(),m.Xist.max()))
for gname in ['Kdm6a','Kdm5c','Eif2s3x','Ddx3x']: print(gname,'OSD-419 / other-female ratio %.2f ; male/female %.2f'%(a[gname].median()/f[gname].median(), m[gname].median()/f[gname].median()))
print('libsize median OSD-419 %.1fM, others %.1fM'%(a.libsize.median()/1e6,oth.libsize.median()/1e6)); print(a.strain.unique(), oth.strain.unique(), oth.study.unique())
