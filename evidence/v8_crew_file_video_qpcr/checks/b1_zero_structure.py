# Structure of exact zeros in DESeq2 log2FC columns; what predicts a zero?
import csv, numpy as np, pandas as pd
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
for sh in ['I4-FP1','I4-RP1','I4-LP4','I4-FP2']:
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    src=raw.iloc[6].tolist(); h=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]
    d=raw.iloc[h+1:]
    fc=[j for j in range(1,W) if src[j]=='featureCounts']
    C=d[fc].astype(float).values
    res=d[[W-6,W-5,W-4,W-3,W-2,W-1]].replace({'NA':np.nan}).astype(float); res.columns=['lfc','p','padj','slfc','sp','spadj']
    res['mean']=C.mean(axis=1); res['maxc']=C.max(axis=1); res['nzero_samples']=(C==0).sum(axis=1); res['ntot']=C.shape[1]
    n=len(res); tested=res.p.notna()
    print('=====',sh,'genes',n,'samples',C.shape[1])
    print('lfc exact zero: all %.4f ; among p non-NA (n=%d) %.4f ; among p NA (n=%d) %.4f'%((res.lfc==0).mean(),tested.sum(),(res.lfc[tested]==0).mean(),(~tested).sum(),(res.lfc[~tested]==0).mean()))
    print('padj non-NA genes:',res.padj.notna().sum(),'zero among them %.4f'%((res.lfc[res.padj.notna()]==0).mean()))
    allzero=(res.maxc==0)
    print('genes with all-zero counts:',allzero.sum(),'; lfc zero among them',(res.lfc[allzero]==0).mean(), '; p NA among them',res.p[allzero].isna().mean())
    nz=res[(res.lfc!=0)]
    print('non-zero lfc: n=%d  |lfc| quantiles'%len(nz),nz.lfc.abs().quantile([0,.1,.5,.9,.99,1]).round(5).tolist())
    print('mean-count quantiles of zero-lfc tested genes:',res['mean'][tested&(res.lfc==0)].quantile([.1,.5,.9,.99]).round(2).tolist())
    print('mean-count quantiles of non-zero-lfc tested genes:',res['mean'][tested&(res.lfc!=0)].quantile([.1,.5,.9,.99]).round(2).tolist())
    # bins of mean count
    bins=[0,0.1,0.5,1,2,5,10,20,50,100,1e9]
    res['bin']=pd.cut(res['mean'],bins,right=False)
    t=res[tested].groupby('bin',observed=True).agg(n=('lfc','size'),zero=('lfc',lambda x:(x==0).mean()),absmed=('lfc',lambda x:x.abs().median()))
    print(t.round(4).to_string())
    # relationship with p: among nonzero lfc genes, p-value
    print('p-value among zero-lfc tested genes quantiles',res.p[tested&(res.lfc==0)].quantile([.05,.5,.95]).round(3).tolist(),'; nonzero',res.p[tested&(res.lfc!=0)].quantile([.05,.5,.95]).round(4).tolist())
    # pipeline lfc zeros
    print('pipeline lfc exact zero',(res.slfc==0).sum(),'nonNA',res.slfc.notna().sum())
