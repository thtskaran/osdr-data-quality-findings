# Is the "+1" offset between the sample columns embedded in the DE table and the Normalized_Counts file a general GeneLab convention?
import pandas as pd, numpy as np, os
for s in (313,314,193,281,418):
    d=f'data/OSD-{s}/'
    de=[f for f in os.listdir(d) if 'differential_expression' in f and 'rRNArm' not in f][0]
    nc=[f for f in os.listdir(d) if f.endswith('Normalized_Counts_GLbulkRNAseq.csv') or f.endswith('rna_seq_Normalized_Counts.csv')]
    nc=[f for f in nc if 'rRNArm' not in f][0]
    N=pd.read_csv(d+nc,index_col=0); hdr=pd.read_csv(d+de,nrows=0).columns
    id_col=[c for c in hdr if c in('ENSEMBL','TAIR','ENTREZID','SYMBOL')][0]
    samp=[c for c in N.columns[:3] if c in hdr]
    D=pd.read_csv(d+de,usecols=[id_col]+samp,index_col=id_col)
    ix=D.index.intersection(N.index); diff=(D.loc[ix,samp].astype(float)-N.loc[ix,samp].astype(float)).values.ravel()
    print(s,de[-45:],'|',nc[-40:],'| id col',id_col,'| rows common',len(ix),'| diff DE-NC: min %.4f max %.4f median %.4f'%(np.nanmin(diff),np.nanmax(diff),np.nanmedian(diff)))
    # rRNArm equivalents
    de2=[f for f in os.listdir(d) if 'differential_expression_rRNArm' in f]; nc2=[f for f in os.listdir(d) if 'Normalized_Counts_rRNArm' in f]
    if de2 and nc2:
        N2=pd.read_csv(d+nc2[0],index_col=0); h2=pd.read_csv(d+de2[0],nrows=0).columns
        sm=[c for c in N2.columns if c in h2]; 
        D2=pd.read_csv(d+de2[0],usecols=[id_col]+sm[:6],index_col=id_col); ix2=D2.index.intersection(N2.index)
        df2=(D2.loc[ix2,sm[:6]].astype(float)-N2.loc[ix2,sm[:6]].astype(float)).values.ravel()
        print('    rRNArm: DE sample cols',sum(c.startswith(N2.columns[0][:3]) for c in h2),'vs NC cols',N2.shape[1],'rows DE?',len(D2),'NC',len(N2),'| diff DE-NC: min %.3f max %.3f median %.3f'%(np.nanmin(df2),np.nanmax(df2),np.nanmedian(df2)),'| n diff>1.0001:',int((np.abs(df2-1)>1e-3).sum()),'of',df2.size)
