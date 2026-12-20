import pandas as pd, numpy as np
Y=['Ddx3y','Eif2s3y','Kdm5d','Uty']; X=['Xist']
for osd,glds,tag in ((759,665,'ON'),(758,664,'RTN')):
    f=f'data/OSD-{osd}/GLDS-{glds}_rna_seq_differential_expression_GLbulkRNAseq.csv'
    hdr=pd.read_csv(f,nrows=0).columns
    sc=[c for c in hdr if c.startswith('MHU-8_') and 'Norm' not in c and c.count('_')>=3 and not any(k in c for k in('Stat','P.value','Adj','Log2','Group','All.','Mean','Std','Sd'))]
    df=pd.read_csv(f,usecols=['SYMBOL']+sc).dropna(subset=['SYMBOL'])
    df=df[df.SYMBOL.isin(X+Y)].drop_duplicates('SYMBOL').set_index('SYMBOL')
    L=np.log2(df.astype(float)+1)
    print('=====',osd,tag,len(sc),'samples; genes found',list(L.index))
    xs=L.loc['Xist']; ys=L.loc[Y].mean()
    out=pd.DataFrame({'Xist_log2':xs.round(2),'Ymean_log2':ys.round(2)})
    out['group']=[c.split('_')[2] for c in out.index]
    print(out.sort_values('Xist_log2',ascending=False).head(6).to_string())
    print('median Xist',xs.median().round(2),'MAD',(xs-xs.median()).abs().median().round(2),'| median Ymean',ys.median().round(2))
    print(out.loc[[c for c in out.index if c.endswith('HGC07')]].to_string())
    rest=out.drop([c for c in out.index if c.endswith('HGC07')])
    print('others: Xist range',rest.Xist_log2.min(),rest.Xist_log2.max(),' Ymean range',rest.Ymean_log2.min(),rest.Ymean_log2.max())
    out.to_csv(f'second-batch/y1/checks/n65_{tag}_table.csv')
