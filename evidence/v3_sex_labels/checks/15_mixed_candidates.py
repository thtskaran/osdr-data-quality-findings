"""Step 15: candidate mixed samples (RNA-seq): Y-positive samples whose Xist is out of line with same-study+tissue Y-positive peers,
and Y-negative samples whose Y genes are out of line (any Y gene >0.5 CPM) with Xist-high."""
import pandas as pd, numpy as np
R=pd.read_csv('external/verification/v3_sex_labels/mouse_rnaseq_detail.csv')
pd.set_option('display.width',250,'display.max_rows',500)
R['grp']=R.study+'|'+R.material.fillna('?')
out=[]
for k,d in R[R.ypos].groupby('grp'):
    lx=np.log2(d.xcpm+1)
    med=lx.median(); mad=max(1.4826*np.median(np.abs(lx-med)),0.3)
    for i,r in d.iterrows():
        z=(np.log2(r.xcpm+1)-med)/mad
        if r.xcpm>=5 and z>4: out.append((r.study,r['sample'],r.source,r.rec,r.material,round(r.xcpm,1),round(np.exp2(med)-1,2),round(z,1),round(r.libsize/1e6,1),round(r.ylog,2),len(d)))
print('Y-positive samples with Xist >=5 CPM and robust z>4 vs same study+tissue Y+ peers')
print(pd.DataFrame(out,columns=['study','sample','source','rec','material','Xist_CPM','peer_median','z','libM','Ylog2','n_peers']).to_string())
# Y-positive but low Y relative to peers
out=[]
for k,d in R[R.ypos].groupby('grp'):
    if len(d)<4: continue
    med=d.ylog.median(); mad=max(1.4826*np.median(np.abs(d.ylog-med)),0.2)
    for i,r in d.iterrows():
        z=(r.ylog-med)/mad
        if z<-4: out.append((r.study,r['sample'],r.source,r.rec,r.material,round(r.ylog,2),round(med,2),round(z,1),round(r.xcpm,1)))
print('\nY-positive samples with Y score >4 MAD below peers')
print(pd.DataFrame(out,columns=['study','sample','source','rec','material','Ylog2','peer_median','z','Xist_CPM']).to_string())
# Y-negative with some Y reads
out=[]
Yc=['Ddx3y','Eif2s3y','Kdm5d','Uty']
for i,r in R[(~R.ypos)].iterrows():
    mx=max(r[c] for c in Yc)
    if mx>=0.5 and r.libsize>5e6: out.append((r.study,r['sample'],r.source,r.rec,r.material,round(r.xcpm,1),*[round(r[c],2) for c in Yc],round(r.libsize/1e6,1)))
print('\nY-negative samples with any Y gene >=0.5 CPM')
print(pd.DataFrame(out,columns=['study','sample','source','rec','material','Xist','Ddx3y','Eif2s3y','Kdm5d','Uty','libM']).to_string())
