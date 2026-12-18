# Frame-level IR(dark) vs white-light(light) classifier, calibrated only on clips whose phase is beyond doubt
# (dark: clips starting 18:00-20:30 UTC; light: clips starting 06:20-12:00 UTC), validated leave-one-clip-out,
# then applied to the clips stamped before 06:00 UTC and to the 06:00:0x clips.
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
df=pd.read_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c10_frame_features.csv')
import re
df['clock']=df.name.map(lambda s:(lambda m:int(m[0])+int(m[1])/60+int(m[2])/3600)(re.match(r'^d?\d+_(\d\d)-(\d\d)-(\d\d)',s).groups()))
df['ctrl']=np.where((df.clock>=18)&(df.clock<20.5),'dark',np.where((df.clock>=6.3)&(df.clock<12),'light',''))
feat=['mean','p50','p90','p99','frac_gt80','frac_lt10','std','spread','fsp10','rmb']
c=df[df.ctrl!=''].copy(); y=(c.ctrl=='light').astype(int)
mk=lambda: make_pipeline(StandardScaler(),LogisticRegression(C=1.0,max_iter=2000,class_weight='balanced'))
# leave-one-clip-out
pred=np.zeros(len(c)); 
for nm in c.name.unique():
    te=(c.name==nm).values; m=mk().fit(c.loc[~te,feat],y[~te]); pred[te]=m.predict_proba(c.loc[te,feat])[:,1]
c['p']=pred
print('controls: %d frames, %d clips (dark %d, light %d)'%(len(c),c.name.nunique(),c[c.ctrl=="dark"].name.nunique(),c[c.ctrl=="light"].name.nunique()))
print('LOCO frame-level accuracy at 0.5: %.3f ; sensitivity(light) %.3f ; specificity(dark) %.3f'%(((c.p>0.5)==y).mean(),(c.p[y==1]>0.5).mean(),(c.p[y==0]<=0.5).mean()))
from sklearn.metrics import roc_auc_score; print('LOCO AUC %.3f'%roc_auc_score(y,c.p))
cl=c.groupby(['name','ctrl']).p.agg(['mean','min','max','size']).round(2); print(cl.to_string())
print('clip-level (mean p>0.5) accuracy: %.3f'%(((cl['mean']>0.5)==(cl.index.get_level_values(1)=='light')).mean()))
# final model on all controls
m=mk().fit(c[feat],y); df['p']=m.predict_proba(df[feat])[:,1]
print('\n=== target clips (all labelled frames; time into clip in 60 s bins; mean P(light) / n) ===')
tg=df[(df.ctrl=='')].copy()
for nm in sorted(tg.name.unique(), key=lambda s:(df[df.name==s].clock.iloc[0])):
    d=tg[tg.name==nm]; 
    b=d.assign(bin=(d.t//60).astype(int)).groupby('bin').p.agg(['mean','size'])
    print('%-34s clock %.3f  frames %3d  mean P(light) %.2f  frac>0.5 %.2f | '%(nm,d.clock.iloc[0],len(d),d.p.mean(),(d.p>0.5).mean())+' '.join(f'{i}:{r["mean"]:.2f}/{int(r["size"])}' for i,r in b.iterrows()))
df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c11_frame_prob.csv',index=False)
