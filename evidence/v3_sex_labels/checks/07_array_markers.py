"""Step 7: microarray scan of GeneLab-processed normalized expression tables (*_array_normalized_expression*.csv, not the probe-level
intensities). For marker genes (by SYMBOL) record per-probe log2 value and its percentile rank among all probes of that array,
and the array's median / 90th percentile, so platform-independent calls can be made."""
import os, re, glob, sys, pandas as pd, numpy as np
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
org=isa.groupby('study').organism.agg(lambda x:x.dropna().mode().iat[0] if x.notna().any() else '')
MK={'Mus musculus':['Xist','Tsix','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Usp9y','Uba1y','Sry','Kdm6a','Kdm5c','Eif2s3x','Ddx3x'],
    'Rattus norvegicus':['Xist','Ddx3y','Eif2s3y','Kdm5d','Uty','Zfy1','Zfy2','Sry','Kdm6a','Kdm5c','Ddx3x'],
    'Homo sapiens':['XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','KDM5D','UTY','ZFY','EIF1AY','USP9Y','NLGN4Y','TXLNGY','TBL1Y','PRKY','SRY','KDM6A','KDM5C','EIF1AX','DDX3X','RPS4X']}
files=[]
for s in sorted(isa.study.unique(), key=lambda x:int(x.split('-')[1])):
    if org[s] not in MK: continue
    for f in sorted(glob.glob(f'data/{s}/*array_normalized_expression*.csv')):
        files.append((s,f))
rows=[]; log=[]
for s,f in files:
    try:
        hdr=pd.read_csv(f,nrows=0).columns.tolist()
        meta=[c for c in hdr if c in ('ENSEMBL','SYMBOL','GENENAME','REFSEQ','ENTREZID','STRING_id','GOSLIM_IDS','ProbesetID','ProbeUID','ProbeName','count_ENSEMBL_mappings')]
        sc=[c for c in hdr if c not in meta]
        dt={c:'float32' for c in sc}
        df=pd.read_csv(f,usecols=['SYMBOL']+sc+[c for c in ('ProbesetID','ProbeName') if c in hdr],dtype=dt)
    except Exception as e:
        log.append((s,f,'ERR '+str(e)[:80])); continue
    pid=df['ProbesetID'] if 'ProbesetID' in df else df.get('ProbeName')
    X=df[sc].values
    # rank percentile per column (fraction of probes with value < x), computed only for marker rows
    sym=df.SYMBOL.astype(str).values
    sel=np.where(np.isin(sym,MK[org[s]]))[0]
    srt=np.sort(X,axis=0)
    med=np.nanmedian(X,axis=0); p90=np.nanpercentile(X,90,axis=0); p10=np.nanpercentile(X,10,axis=0)
    n=X.shape[0]
    log.append((s,os.path.basename(f),X.shape,len(sel)))
    for i in sel:
        for j,c in enumerate(sc):
            v=X[i,j]
            pr=np.searchsorted(srt[:,j],v)/n if not np.isnan(v) else np.nan
            rows.append((s,os.path.basename(f),c,sym[i],str(pid.iloc[i]),float(v),pr,med[j],p90[j],p10[j]))
    del df,X,srt
res=pd.DataFrame(rows,columns=['study','file','sample','symbol','probe','value','prank','arr_median','arr_p90','arr_p10'])
res.to_csv('external/verification/v3_sex_labels/array_marker_values.csv',index=False)
for l in log: print(l)
