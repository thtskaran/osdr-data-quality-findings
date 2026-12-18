"""Step 4: wide per-sample table of marker CPM (RNA-seq) + exploration of bimodality (text histograms)."""
import pandas as pd, numpy as np
r=pd.read_csv('external/verification/v3_sex_labels/rnaseq_marker_counts.csv')
r['cpm']=r['count']/r.libsize*1e6
# dedupe: if a study has several files, keep a file tag in the key
w=r.pivot_table(index=['study','sample','file','species','libsize'],columns='symbol',values='cpm',aggfunc='first').reset_index()
w.to_csv('external/verification/v3_sex_labels/rnaseq_wide_cpm.csv',index=False)
print(w.shape, w.species.value_counts())
Y={'mus_musculus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'rattus_norvegicus':['Ddx3y','Eif2s3y','Kdm5d','Uty'],'homo_sapiens':['DDX3Y','KDM5D','UTY','RPS4Y1','EIF1AY','ZFY']}
for sp,cols in Y.items():
    s=w[w.species==sp].copy()
    s['ylog']=np.log2(s[cols]+1).mean(axis=1)
    xc='Xist' if sp=='mus_musculus' else 'XIST'
    if xc in s: s['xlog']=np.log2(s[xc]+1)
    print('\n',sp,len(s))
    print('Y score hist (log2 mean CPM+1):')
    h,e=np.histogram(s.ylog,bins=np.arange(0,9,0.5)); 
    for a,b in zip(e[:-1],h): print(f'{a:4.1f} {b:5d} '+'#'*int(b/max(1,h.max()/60)))
    if 'xlog' in s:
        print('Xist hist (log2 CPM+1):')
        h,e=np.histogram(s.xlog,bins=np.arange(0,11,0.5))
        for a,b in zip(e[:-1],h): print(f'{a:4.1f} {b:5d} '+'#'*int(b/max(1,h.max()/60)))
