# Calibrate a per-frame light/IR discriminator on clips whose phase is not in doubt, then apply it, frame by frame,
# to the clips with a time stamp before 06:00 UTC. Control clips: dark = names with time 18:00-20:00; light = names with 06:00-11:37 and >=06:00 sharp.
import pandas as pd, numpy as np, re
df=pd.read_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c7_frame_colour.csv')
df['clock']=df.name.str.extract(r'^d?\d+_(\d\d)-(\d\d)-(\d\d)').astype(int).apply(lambda r:r[0]+r[1]/60+r[2]/3600,axis=1)
df['abs_h']=df.clock+df.t_in_clip_s/3600   # approximate wall-clock hour of the frame (start + offset), ignoring trimming
df['ctrl']=np.where((df.clock>=18)&(df.clock<20.5),'dark',np.where((df.clock>=6.0)&(df.clock<12),'light',''))
# the 05:4x-05:5x clips and the 06:00:xx clips are excluded from controls where clock < 6.005
df.loc[df.clock<6.0,'ctrl']=''
df.loc[(df.clock>=6.0)&(df.clock<6.01),'ctrl']=''   # keep sharp 06:00:0x clips out of the controls too
c=df[df.ctrl!='']
print('controls: frames',len(c),'clips',c.name.nunique(), c.groupby('ctrl').name.nunique().to_dict())
# discriminator: frac_spread_gt10 (colour tint present). choose threshold by best accuracy at clip-frame level
best=None
for th in np.linspace(0.001,0.2,400):
    pred=np.where(c.frac_spread_gt10>th,'light','dark'); acc=(pred==c.ctrl).mean()
    if best is None or acc>best[1]: best=(th,acc)
th=best[0]; print('best threshold frac_spread_gt10 > %.4f  frame-level accuracy %.3f'%best)
from sklearn.metrics import roc_auc_score
print('AUC (frame level) frac_spread_gt10: %.3f ; mean_spread: %.3f ; brightness: %.3f'%(roc_auc_score(c.ctrl=='light',c.frac_spread_gt10),roc_auc_score(c.ctrl=='light',c.mean_spread),roc_auc_score(c.ctrl=='light',c.mean_brightness)))
# clip-level (mean over frames of the clip) accuracy of the same rule
cl=c.groupby(['name','ctrl']).frac_spread_gt10.mean().reset_index()
print('clip-level control accuracy: %.3f (n=%d)'%(((cl.frac_spread_gt10>th).map({True:'light',False:'dark'})==cl.ctrl).mean(),len(cl)))
print(cl.sort_values('frac_spread_gt10').to_string())
df['pred']=np.where(df.frac_spread_gt10>th,'light','dark')
# frame-level error by control class
print('frame-level: P(pred light | dark ctrl) = %.3f ; P(pred dark | light ctrl) = %.3f'%((c.frac_spread_gt10[c.ctrl=='dark']>th).mean(),(c.frac_spread_gt10[c.ctrl=='light']<=th).mean()))
print('\n=== clips with clock < 06:00 and the 06:00:0x clips: fraction of frames predicted light, by 60-s bins of time in clip ===')
for nm in sorted(df[(df.clock<6.01)].name.unique()):
    d=df[df.name==nm]
    d=d.assign(bin=(d.t_in_clip_s//60).astype(int))
    g=d.groupby('bin').agg(n=('pred','size'),light=('pred',lambda x:(x=='light').mean()))
    print(nm,'clip frac light %.2f (n=%d)'%((d.pred=='light').mean(),len(d)),' bins(min:light/n):',' '.join(f'{b}:{r.light:.1f}/{int(r.n)}' for b,r in g.iterrows()))
df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/c8_frame_pred.csv',index=False)
