"""Step 5: sex calls for RNA-seq samples. Thresholds come from a 2-component KDE valley of the pooled
distribution of each marker score (per species); +-0.75 log2 around the valley is an intermediate band."""
import pandas as pd, numpy as np
from sklearn.mixture import GaussianMixture
w=pd.read_csv('external/verification/v3_sex_labels/rnaseq_wide_cpm.csv')
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
Y={'mus_musculus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'rattus_norvegicus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'homo_sapiens':['DDX3Y','KDM5D','UTY','RPS4Y1','EIF1AY','ZFY']}
XC={'mus_musculus':'Xist','rattus_norvegicus':None,'homo_sapiens':'XIST'}
out=[]; thr={}
for sp in Y:
    s=w[w.species==sp].copy()
    cols=[c for c in Y[sp] if c in s]
    s['ylog']=np.log2(s[cols]+1).mean(axis=1)
    s['ny']=(s[cols]>=1).sum(axis=1)  # number of Y genes with >=1 CPM
    xc=XC[sp]
    s['xlog']=np.log2(s[xc]+1) if xc else np.nan
    def cut(v):
        # valley of a Gaussian KDE between the lowest mode and the highest mode (data-driven bimodality threshold)
        from scipy.stats import gaussian_kde
        v=v.dropna().values
        grid=np.linspace(0,v.max(),800); k=gaussian_kde(v,bw_method=0.12)(grid)
        # lowest mode = argmax in lower part; high mode = argmax over values above midpoint of range
        i_hi=np.argmax(np.where(grid>v.max()*0.35,k,0)); i_lo=np.argmax(np.where(grid<v.max()*0.2,k,0))
        seg=k[i_lo:i_hi]; iv=i_lo+np.argmin(seg); val=grid[iv]
        return (grid[i_lo],grid[i_hi]),val-0.75,val,val+0.75
    ym,ylo,ymid,yhi=cut(s.ylog); thr[(sp,'Y')]=(ym,ylo,ymid,yhi)
    print(sp,'Y score GMM means',ym,'lo<=',round(ylo,2),'valley',round(ymid,2),'hi>=',round(yhi,2))
    if xc:
        xm,xlo,xmid,xhi=cut(s.xlog); thr[(sp,'X')]=(xm,xlo,xmid,xhi)
        print(sp,'Xist GMM means',xm,'lo<=',round(xlo,2),'valley',round(xmid,2),'hi>=',round(xhi,2))
    s['y_pos']=np.where(s.ylog>=yhi,'hi',np.where(s.ylog<=ylo,'lo','mid'))
    if xc: s['x_pos']=np.where(s.xlog>=xhi,'hi',np.where(s.xlog<=xlo,'lo','mid'))
    else: s['x_pos']='NA'
    out.append(s)
S=pd.concat(out)
def call(r):
    if r.x_pos=='NA':
        return {'hi':'male','lo':'female?','mid':'ambiguous'}[r.y_pos]
    if r.y_pos=='hi' and r.x_pos=='lo': return 'male'
    if r.y_pos=='lo' and r.x_pos=='hi': return 'female'
    if r.y_pos=='hi' and r.x_pos=='hi': return 'mixed'
    if r.y_pos=='lo' and r.x_pos=='lo': return 'no_signal'
    return 'ambiguous'
S['called']=S.apply(call,axis=1)
S.to_csv('external/verification/v3_sex_labels/rnaseq_calls_raw.csv',index=False)
print(S.groupby('species').called.value_counts())
