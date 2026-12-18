"""Step 12: final calls for GeneLab-processed microarray tables.
X axis: Xist/XIST percentile rank of the best probe (>=0.85 HI, <=0.55 LO, else MID). Bimodal on every platform (see 08/11 outputs).
Y axis: mean percentile rank of 'validated' Y probes. Validated = probe AUC>=0.97 for XistLO vs XistHI inside its platform group
(unsupervised, recorded sex unused). Groups with no contrast fall back to the core Y genes (all probes) and are flagged 'Y_unvalidated'.
Y threshold = midpoint of the two 1-D k-means centres of the group (if contrast) else the pooled threshold of the same organism."""
import pandas as pd, numpy as np
from sklearn.cluster import KMeans
a=pd.read_pickle('external/verification/v3_sex_labels/array_marker_values_grp.pkl')
auc=pd.read_csv('external/verification/v3_sex_labels/array_probe_auc.csv')
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
isa['rec']=isa.sex_raw.fillna('').str.lower().replace({'':'none','not applicable':'NA','not available':'NA'})
core={'Mus':['Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Usp9y'],'Hom':['RPS4Y1','RPS4Y2','DDX3Y','KDM5D','EIF1AY','USP9Y','ZFY','TXLNGY'],'Rat':['Ddx3y','Eif2s3y','Kdm5d','Uty']}
Ysym=set(sum(core.values(),[]))
good=auc[(auc.auc>=0.97)&(auc.symbol.isin(Ysym))]
xs=a[a.symbol.isin(['Xist','XIST'])].groupby(['study','sample']).prank.max().rename('xr').reset_index()
rows=[]; gthr={}
for grp,d in a.groupby('grp'):
    o=grp[:3]
    gp=set(good[good.grp==grp].probe)
    if gp:
        yd=d[d.probe.isin(gp)&d.symbol.isin(Ysym)]; flag='validated'
    else:
        yd=d[d.symbol.isin(core[o])]; flag='Y_unvalidated'
    ys=yd.groupby(['study','sample']).prank.mean().rename('yr').reset_index()
    ys['yflag']=flag; ys['grp']=grp
    # per-group threshold
    if flag=='validated':
        km=KMeans(2,random_state=0,n_init=10).fit(ys[['yr']]); c=np.sort(km.cluster_centers_.ravel()); thr=c.mean()
        gthr[grp]=thr
    rows.append(ys)
Y=pd.concat(rows)
for grp in Y.grp.unique():
    if grp not in gthr:
        o=grp[:3]; cand=[v for g,v in gthr.items() if g[:3]==o]
        gthr[grp]=np.median(cand) if cand else 0.30
Y['ythr']=Y.grp.map(gthr)
W=Y.merge(xs,on=['study','sample'],how='outer')
W['org']=W.study.map(a.drop_duplicates('study').set_index('study').org)
W['grp']=W.grp.fillna(W.study.map(a.drop_duplicates('study').set_index('study').grp))
W['xcls']=np.where(W.xr.isna(),'NA',np.where(W.xr>=0.85,'HI',np.where(W.xr<=0.55,'LO','MID')))
W['ycls']=np.where(W.yr.isna(),'NA',np.where(W.yr>=W.ythr+0.07,'HI',np.where(W.yr<=W.ythr-0.07,'LO','MID')))
def call(r):
    x,y=r.xcls,r.ycls
    if x=='NA' and y=='NA': return 'no_probes'
    if x=='HI' and y in('LO','NA'): return 'female'
    if x=='LO' and y=='HI': return 'male'
    if x=='HI' and y=='HI': return 'mixed'
    if x=='LO' and y=='LO': return 'no_signal'
    if x=='NA' and y=='LO': return 'female?'
    if x=='NA' and y=='HI': return 'male?'
    if x=='LO' and y=='NA': return 'male?'
    return 'ambiguous'
W['called']=W.apply(call,axis=1)
m=W.merge(isa[['study','sample','source','rec','material']],on=['study','sample'],how='left')
m['rec']=m.rec.fillna('unmatched')
m.to_csv('external/verification/v3_sex_labels/array_calls_final.csv',index=False)
print('group thresholds',{k:round(v,3) for k,v in gthr.items()})
print(Y.groupby('grp').yflag.first().to_dict())
print('unmatched sample names:',m[m.rec=='unmatched'].groupby('study').size().to_dict())
for s,g in m.groupby('study',sort=False):
    c=g.groupby(['rec','called']).size()
    print(s,g.grp.iat[0],g.yflag.iat[0],' '.join(f'{r}>{b}:{n}' for (r,b),n in c.items()))
