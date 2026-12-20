# positive control (females) and negative control (males) for the Xist / Y-gene readout, same NASA pipeline
import pandas as pd, numpy as np
Y=['Ddx3y','Eif2s3y','Kdm5d','Uty']
for osd,glds,sex in ((240,240,'Female (RR-5 dorsal skin)'),(238,238,'Male (MHU-2 dorsal skin)')):
    import glob
    f=glob.glob(f'data/OSD-{osd}/GLDS-{glds}_rna_seq_differential_expression_GLbulkRNAseq.csv')[0]
    hdr=pd.read_csv(f,nrows=0).columns
    sc=[c for c in hdr if c.startswith(('Mmus','RR','MHU')) and not any(k in c for k in('Stat','P.value','Adj','Log2','Group','All.','Mean','Std'))]
    df=pd.read_csv(f,usecols=['SYMBOL']+sc).dropna(subset=['SYMBOL'])
    df=df[df.SYMBOL.isin(['Xist']+Y)].drop_duplicates('SYMBOL').set_index('SYMBOL')
    L=np.log2(df.astype(float)+1)
    print(sex,osd,len(sc),'samples: Xist log2 median',L.loc['Xist'].median().round(2),'range',L.loc['Xist'].min().round(2),L.loc['Xist'].max().round(2),
          '| Y mean log2 median',L.loc[[g for g in Y if g in L.index]].mean().median().round(2))
