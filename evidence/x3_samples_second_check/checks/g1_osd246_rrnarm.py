import pandas as pd, numpy as np
d='data/OSD-246/'; s='_GLbulkRNAseq.csv'
for tag,de,nc in [('MAIN','GLDS-246_rna_seq_differential_expression'+s,'GLDS-246_rna_seq_Normalized_Counts'+s),
                  ('rRNArm','GLDS-246_rna_seq_differential_expression_rRNArm'+s,'GLDS-246_rna_seq_Normalized_Counts_rRNArm'+s)]:
    h=pd.read_csv(d+nc,nrows=0).columns.tolist(); print('\n=====',tag,'norm counts file columns',len(h),h[:2])
    N=pd.read_csv(d+nc,index_col=0)
    hd=pd.read_csv(d+de,nrows=0).columns.tolist()
    samp=[c for c in hd if c.startswith('Mmus_')]
    D=pd.read_csv(d+de,usecols=['ENSEMBL']+samp,index_col='ENSEMBL')
    print('DE embedded sample cols',len(samp),'; norm-count cols',N.shape[1],'; same set',set(samp)==set(N.columns),'; same order',samp==list(N.columns))
    print('only in DE:',sorted(set(samp)-set(N.columns)),'only in NC:',sorted(set(N.columns)-set(samp)))
    print('rows DE',len(D),'NC',len(N),'common ids',len(D.index.intersection(N.index)),'dupes DE',D.index.duplicated().sum(),'NC',N.index.duplicated().sum())
    ix=D.index.intersection(N.index); cs=[c for c in samp if c in N.columns]
    diff=(D.loc[ix,cs].astype(float)-N.loc[ix,cs].astype(float))
    print('max abs diff overall',np.nanmax(np.abs(diff.values)),'; cells with |diff|>1e-6:',(np.abs(diff.values)>1e-6).sum(),'of',diff.size)
    per=np.abs(diff).max()
    print('per-sample max abs diff (nonzero only):'); print(per[per>1e-6].round(2).to_string())
    ngene=(np.abs(diff).max(axis=1)>1e-6); print('genes with any diff:',ngene.sum(),'of',len(ix))
    big=np.abs(diff).stack().sort_values(ascending=False).head(8); print(big.round(1).to_string())
    # relative size
    rel=(np.abs(diff)/(N.loc[ix,cs].astype(float).abs()+1)).values; print('max relative diff (|d|/(x+1))',np.nanmax(rel))
    # what column ordering mismatch? test if DE col X equals NC col Y
    if ngene.sum():
        Dv=D.loc[ix,cs].astype(float).values; Nv=N.loc[ix,cs].astype(float).values
        for j,c in enumerate(cs):
            if per[c]>1e-6:
                m=[(k,np.nanmax(np.abs(Dv[:,j]-Nv[:,k]))) for k in range(len(cs))]
                bm=min(m,key=lambda t:t[1]); print(c,'best matching NC column:',cs[bm[0]],'maxdiff',round(bm[1],3),' own maxdiff',round(per[c],2))
