"""Step 17: (a) X-escapee dosage test for the Y-negative/Xist-low animals: XO predicts escapee (Kdm6a,Kdm5c,Eif2s3x,Ddx3x) CPM ~ half of
same-study same-tissue XX females; XY males have the Y paralogs (Uty,Kdm5d,Eif2s3y,Ddx3y) so would show Y reads (they have none).
(b) animal counts for the denominator."""
import pandas as pd, numpy as np, re
R=pd.read_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail.csv')
pd.set_option('display.width',250,'display.max_rows',500)
esc=['Kdm6a','Kdm5c','Eif2s3x','Ddx3x']
R['xo']=(~R.ypos)&(R.xlog<4.28)&R.rec.eq('female')
sus=R[R.xo & ~R.study.isin(['OSD-419'])]
rows=[]
for i,r in sus.iterrows():
    peers=R[(R.study==r.study)&(R.material==r.material)&(~R.ypos)&(R.xlog>=4.28)&(R.file==r.file)]
    m=R[(R.study==r.study)&(R.material==r.material)&(R.ypos)&(R.file==r.file)]
    rows.append(dict(study=r.study,sample=r['sample'],source=r.source,tissue=r.material,n_XXpeers=len(peers),n_malepeers=len(m),
      **{f'{g}_ratio_vs_XX':round(r[g]/peers[g].median(),2) if len(peers) else np.nan for g in esc},
      **{f'{g}_cpm':round(r[g],1) for g in esc}, Xist_cpm=round(r.Xist,2), XXpeer_Xist_med=round(peers.Xist.median(),1) if len(peers) else np.nan))
t=pd.DataFrame(rows); print(t.to_string())
t.to_csv('external/verification/v3_sex_labels/xo_escapee_dosage.csv',index=False)
# overall: XX female vs male escapee ratio per tissue for reference (expected female/male for escapees)
ref=[]
for (st,mat),d in R.groupby(['study','material']):
    f=d[(~d.ypos)&(d.xlog>=4.28)]; m=d[d.ypos]
    if len(f)>=3 and len(m)>=3: ref.append({g:f[g].median()/m[g].median() for g in esc}|{'study':st,'mat':mat})
ref=pd.DataFrame(ref); print('\nXX/XY ratio of escapees within study+tissue (n=%d groups)'%len(ref)); print(ref[esc].describe().round(2))
# animal counts
R['animal']=R.source.astype(str)+'|'+R.strain.astype(str)+'|'+R['sample'].astype(str).str.split('_').str[-1]
R['animal']=R.animal.str.replace(r'_techrep\d+','',regex=True)
F=R[R.rec.eq('female')&(~R.ypos)]
M=R[R.rec.eq('male')&R.ypos]
print('\nfemale-labelled RNA-seq mouse: samples',len(R[R.rec=='female']),'animals(approx key)',R[R.rec=='female'].animal.nunique(),'| Y-negative samples',len(F),'animals',F.animal.nunique())
print('male-labelled: samples',len(R[R.rec=='male']),'animals',R[R.rec=='male'].animal.nunique())
print('XO-like animals', sus.assign(animal=sus.source.astype(str)).source.nunique(), sorted(set(sus.source.astype(str))))
R.to_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail2.csv',index=False)
