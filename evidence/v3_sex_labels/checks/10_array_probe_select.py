"""Step 10: per platform group (organism + probe count of the GeneLab table), find which sex-marker probes are informative:
pooled across all studies of the group, fit a 2-component Gaussian mixture to each probe (log2 value) and report separation
D=|m1-m2|/sqrt((s1^2+s2^2)/2) and the share of samples in the upper component. Probes of Y genes are 'informative' if D>=4 and the
upper-component samples are the ones with low Xist (anti-correlation)."""
import pandas as pd, numpy as np
from sklearn.mixture import GaussianMixture
a=pd.read_csv('external/verification/v3_sex_labels/array_marker_values.csv')
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
org=isa.groupby('study').organism.agg(lambda x:x.dropna().mode().iat[0] if x.notna().any() else '')
import re
shape={}
for line in open('research_notes/NASA record verification/v3_sex_labels/checks/07_array_markers.out'):
    m=re.match(r"\('(OSD-\d+)', '[^']+', \((\d+), (\d+)\), (\d+)\)",line)
    if m: shape[m.group(1)]=int(m.group(2))
a['org']=a.study.map(org); a['np']=a.study.map(shape)
a['grp']=a.org.str[:3]+'_'+a.np.astype(str)
a.to_pickle('external/verification/v3_sex_labels/array_marker_values_grp.pkl')
print(a.groupby('grp').study.agg(lambda x:sorted(set(x),key=lambda s:int(s[4:]))).to_string())
res=[]
for grp,d in a.groupby('grp'):
    for (sym,probe),p in d.groupby(['symbol','probe']):
        v=p.value.values.reshape(-1,1)
        if len(v)<6 or np.std(v)<1e-6: continue
        try:
            g=GaussianMixture(2,random_state=0,n_init=3,reg_covar=1e-3).fit(v)
        except Exception: continue
        mu=g.means_.ravel(); sd=np.sqrt(g.covariances_.ravel()); w=g.weights_
        i=np.argsort(mu); D=abs(mu[i[1]]-mu[i[0]])/np.sqrt((sd[0]**2+sd[1]**2)/2)
        res.append((grp,sym,probe,len(v),round(mu[i[0]],2),round(mu[i[1]],2),round(D,1),round(w[i[1]],2)))
r=pd.DataFrame(res,columns=['grp','symbol','probe','n','mu_lo','mu_hi','D','w_hi'])
r.to_csv('external/verification/v3_sex_labels/array_probe_separation.csv',index=False)
pd.set_option('display.width',200,'display.max_rows',1000)
print(r[r.symbol.isin(['XIST','Xist','RPS4Y1','DDX3Y','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','EIF1AY','UTY','KDM5D','ZFY','USP9Y','TXLNGY','RPS4Y2'])].to_string())
