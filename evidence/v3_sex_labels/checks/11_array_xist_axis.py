"""Step 11: Xist-percentile as an unsupervised sex axis (Xist rank >=0.85 'XistHI', <=0.55 'XistLO'; recorded sex NOT used); per platform
group evaluate each Y probe's AUC for separating XistLO (male-like) from XistHI (female-like) samples. Also list groups with no contrast."""
import pandas as pd, numpy as np
from sklearn.metrics import roc_auc_score
a=pd.read_pickle('external/verification/v3_sex_labels/array_marker_values_grp.pkl')
xs=a[a.symbol.isin(['Xist','XIST'])].groupby(['study','sample']).prank.max().rename('xr').reset_index()
xs['xcls']=np.where(xs.xr>=0.85,'HI',np.where(xs.xr<=0.55,'LO','mid'))
a=a.merge(xs,on=['study','sample'],how='left')
print(xs.groupby('study').xcls.value_counts().unstack(fill_value=0).to_string())
out=[]
for grp,d in a.groupby('grp'):
    cls=d[d.xcls.isin(['HI','LO'])]
    if cls.groupby('sample').xcls.first().nunique()<2: 
        print('NO CONTRAST in group',grp, sorted(set(d.study))); continue
    for (sym,probe),p in cls[~cls.symbol.isin(['Xist','XIST','Tsix','TSIX'])].groupby(['symbol','probe']):
        y=(p.xcls=='LO').astype(int)
        if y.nunique()<2: continue
        auc=roc_auc_score(y,p.value)
        out.append((grp,sym,probe,len(p),(y==1).sum(),round(auc,3),round(p[y==1].value.mean(),2),round(p[y==0].value.mean(),2)))
r=pd.DataFrame(out,columns=['grp','symbol','probe','n','nLO','auc','mean_LO(male-like)','mean_HI(female-like)'])
r.to_csv('external/verification/v3_sex_labels/array_probe_auc.csv',index=False)
pd.set_option('display.width',200,'display.max_rows',1000)
print(r[r.auc>0.97].sort_values(['grp','auc'],ascending=[True,False]).to_string())
