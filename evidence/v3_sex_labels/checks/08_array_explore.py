import pandas as pd, numpy as np
a=pd.read_csv('external/verification/v3_sex_labels/array_marker_values.csv')
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
org=isa.groupby('study').organism.agg(lambda x:x.dropna().mode().iat[0] if x.notna().any() else '')
a['org']=a.study.map(org)
YG={'Mus musculus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'Rattus norvegicus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'Homo sapiens':['RPS4Y1','DDX3Y','KDM5D','UTY','EIF1AY','ZFY','USP9Y']}
XG={'Mus musculus':'Xist','Rattus norvegicus':'Xist','Homo sapiens':'XIST'}
# gene-level: max prank over probes
g=a.groupby(['study','sample','org','symbol']).agg(prank=('prank','max'),value=('value','max'),med=('arr_median','first'),p90=('arr_p90','first')).reset_index()
rows=[]
for (s,smp,o),d in g.groupby(['study','sample','org']):
    y=d[d.symbol.isin(YG[o])]; x=d[d.symbol==XG[o]]
    rows.append(dict(study=s,sample=smp,org=o,ny=len(y),yscore=y.prank.median() if len(y) else np.nan,ymax=y.prank.max() if len(y) else np.nan,
       xscore=x.prank.max() if len(x) else np.nan, xval=x.value.max() if len(x) else np.nan, yval=y.value.median() if len(y) else np.nan, med=d.med.iat[0], p90=d.p90.iat[0]))
w=pd.DataFrame(rows); w.to_csv('external/verification/v3_sex_labels/array_wide.csv',index=False)
print(w.groupby('org')[['yscore','xscore']].describe().T)
for o in w.org.unique():
    d=w[w.org==o]
    for c in ['yscore','xscore']:
        print(o,c); h,e=np.histogram(d[c].dropna(),bins=np.linspace(0,1,21))
        for a1,b in zip(e[:-1],h): print(f'{a1:4.2f} {b:5d} '+'#'*int(b/max(1,h.max()/50)))
print(w.groupby('study').agg(n=('sample','size'),ny=('ny','max'),ymin=('yscore','min'),ymaxx=('yscore','max'),xmin=('xscore','min'),xmax=('xscore','max')).round(2).to_string())
