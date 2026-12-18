"""Step 16c: sex calls for GEO-derived arrays (same logic as step 12, platform group = GPL id), mapped to OSD samples via GSM ids in the ISA."""
import pandas as pd, numpy as np, glob, re, os
from sklearn.cluster import KMeans
from sklearn.metrics import roc_auc_score
M={'GSE12312':'OSD-32','GSE14798':'OSD-51','GSE45606':'OSD-88','GSE67243':'OSD-89','GSE78980':'OSD-107','GSE93860':'OSD-114','GSE95050':'OSD-130','GSE64950':'OSD-140','GSE42233':'OSD-148','GSE27520':'OSD-149','GSE33172':'OSD-156','GSE52690':'OSD-159','GSE12435':'OSD-175','GSE104999':'OSD-195','GSE1293':'OSD-228','GSE126769':'OSD-266','GSE96565':'OSD-275','GSE101212':'OSD-283','GSE52918':'OSD-285','GSE101299':'OSD-297','GSE161618':'OSD-396','GSE63952':'OSD-410','GSE119634':'OSD-430','GSE71975':'OSD-432','GSE186278':'OSD-536','GSE226973':'OSD-942','GSE104121':'OSD-972','GSE14290':'OSD-973/974','GSE76357':'OSD-1015','GSE90909':'OSD-1012','GSE198322':'OSD-484','GSE21093':'OSD-18','GSE47126':'OSD-53','GSE54213':'OSD-54','GSE57408':'OSD-56','GSE44282':'OSD-73','GSE37233':'OSD-94','GSE12647':'OSD-115','GSE93838':'OSD-225','GSE32077':'OSD-33','GSE4209':'OSD-5','GSE16518':'OSD-2','GSE16519':'OSD-9','GSE1105':'OSD-19','GSE74708':'OSD-174','GSE18760':'OSD-176','GSE44201':'OSD-157'}
a=pd.read_csv('external/verification/v3_sex_labels/geo_marker_values_all.csv')
meta=pd.read_csv('external/verification/v3_sex_labels/geo_sample_meta_all.csv')
a['org']=np.where(a.symbol.str[0].str.isupper()&a.symbol.str.isupper(),'Hom','Mus')
Y={'Mus':['Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Usp9y'],'Hom':['RPS4Y1','RPS4Y2','DDX3Y','KDM5D','EIF1AY','USP9Y','ZFY','TXLNGY','UTY']}
a['grp']=a.gpl+'|'+a.gse
xs=a[a.symbol.isin(['Xist','XIST'])].groupby(['gse','gsm']).prank.max().rename('xr').reset_index()
xs['xcls']=np.where(xs.xr>=0.85,'HI',np.where(xs.xr<=0.55,'LO','MID'))
a=a.merge(xs,on=['gse','gsm'],how='left')
rows=[]; thr={}; flags={}
for gpl,d in a.groupby('gpl'):
    o=d.org.iat[0]; ys=d[d.symbol.isin(Y[o])]
    cls=ys[ys.xcls.isin(['HI','LO'])]
    good=set()
    if cls.groupby('gsm').xcls.first().nunique()==2:
        for (sy,pr),p in cls.groupby(['symbol','probe']):
            yy=(p.xcls=='LO').astype(int)
            if yy.nunique()==2 and roc_auc_score(yy,p.value)>=0.97: good.add(pr)
    if good: sel=ys[ys.probe.isin(good)]; flags[gpl]='validated'
    else: sel=ys; flags[gpl]='Y_unvalidated'
    s=sel.groupby(['gse','gsm']).prank.mean().rename('yr').reset_index(); s['gpl']=gpl
    if flags[gpl]=='validated':
        km=KMeans(2,random_state=0,n_init=10).fit(s[['yr']]); cc=np.sort(km.cluster_centers_.ravel()); thr[gpl]=cc.mean()
        if cc[1]-cc[0]<0.35: flags[gpl]='Y_weak_separation'
    rows.append(s)
Yd=pd.concat(rows)
for g in Yd.gpl.unique(): thr.setdefault(g,0.30)
Yd['ythr']=Yd.gpl.map(thr); Yd['yflag']=Yd.gpl.map(flags)
W=Yd.merge(xs,on=['gse','gsm'],how='outer')
W.loc[W.yflag=='Y_weak_separation','yr']=np.nan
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
# map GSM to ISA samples
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples_v2.csv')
gsmmap=[]
for g,osd in M.items():
    for o in osd.split('/'):
        o=o if o.startswith('OSD') else 'OSD-'+o
        for f in glob.glob(f'data/{o}/*ISA*/s_*.txt')+glob.glob(f'data/{o}/*ISA*/a_*.txt'):
            df=pd.read_csv(f,sep='\t',dtype=str,on_bad_lines='skip')
            for _,r in df.iterrows():
                for gs in set(re.findall(r'GSM\d+',' '.join(str(x) for x in r.values))):
                    gsmmap.append((g,gs,o,r.get('Sample Name')))
gm=pd.DataFrame(gsmmap,columns=['gse','gsm','study','isa_sample']).drop_duplicates()
m=W.merge(gm,on=['gse','gsm'],how='left').merge(isa[['study','sample','source','rec2','material','factor_sex','sex_raw']].rename(columns={'sample':'isa_sample'}),on=['study','isa_sample'],how='left')
m=m.merge(meta[['gse','gsm','title','chars']],on=['gse','gsm'],how='left')
m['rec']=m.rec2.fillna('none').replace({'':'none'})
m.to_csv('external/verification/v3_sex_labels/array_calls_geo.csv',index=False)
print('platform flags',flags)
print('unmapped GSM:',m.study.isna().sum(),'of',len(m))
for s,g in m.groupby('study',sort=False):
    c=g.groupby(['rec','called']).size()
    print(s,g.gpl.iat[0],g.yflag.iat[0],' '.join(f'{r}>{b}:{n}' for (r,b),n in c.items()))
