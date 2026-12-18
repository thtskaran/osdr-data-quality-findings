import pandas as pd, numpy as np
d='data/OSD-246/'; s='_GLbulkRNAseq.csv'
def load(de,nc):
    N=pd.read_csv(d+nc,index_col=0)
    samp=[c for c in pd.read_csv(d+de,nrows=0).columns if c.startswith('Mmus_')]
    D=pd.read_csv(d+de,usecols=['ENSEMBL']+samp,index_col='ENSEMBL')
    return D,N
Dm,Nm=load('GLDS-246_rna_seq_differential_expression'+s,'GLDS-246_rna_seq_Normalized_Counts'+s)
Dr,Nr=load('GLDS-246_rna_seq_differential_expression_rRNArm'+s,'GLDS-246_rna_seq_Normalized_Counts_rRNArm'+s)
# MAIN: constant offset?
ix=Dm.index.intersection(Nm.index); df=(Dm.loc[ix]-Nm.loc[ix][Dm.columns])
vals=df.values.ravel(); print('MAIN DE-NC difference: unique rounded values',np.unique(np.round(vals,6))[:5],'min',vals.min(),'max',vals.max(),'median',np.median(vals))
print('MAIN example', Dm.iloc[0,:3].tolist(), Nm.loc[Dm.index[0]].iloc[:3].tolist())
print('MAIN min value in DE',Dm.values.min(),' in NC',Nm.values.min())
# rRNArm
print('\nrRNArm rows: DE',len(Dr),'NC',len(Nr),' DE-only ids',len(Dr.index.difference(Nr.index)),' NC-only',len(Nr.index.difference(Dr.index)))
ix=Dr.index.intersection(Nr.index); cs=[c for c in Nr.columns]
A=Dr.loc[ix,cs]; B=Nr.loc[ix,cs]
print('min DE',A.values.min(),'min NC',B.values.min())
ratio=((A+0)/(B+1e-9)).replace([np.inf,-np.inf],np.nan)
print('DE/NC ratio quantiles for NC>100:',ratio[B>100].stack().quantile([.01,.05,.5,.95,.99]).round(3).to_dict())
dd=(A-B).abs(); print('abs diff quantiles over all cells',dd.stack().quantile([.5,.9,.99,.999,1]).round(2).to_dict())
# is DE table = normalised counts of the main (rRNA-included) analysis?
ix2=Dr.index.intersection(Nm.index); print('DE_rRNArm vs main NC: common ids',len(ix2))
A2=Dr.loc[ix2,Nm.columns]; B2=Nm.loc[ix2,Nm.columns]; print('abs diff vs MAIN NC quantiles',(A2-B2).abs().stack().quantile([.5,.9,.99,1]).round(2).to_dict())
# correlation per sample between DE embedded and NC rRNArm
r=[np.corrcoef(np.log2(A[c]+1),np.log2(B[c]+1))[0,1] for c in cs]; print('per-sample log-correlation DE vs NC(rRNArm): min',round(min(r),4),'max',round(max(r),4))
# column sums
print('column sums (DE rRNArm / NC rRNArm / NC main), first 3 samples')
for c in cs[:3]: print(c,round(Dr[c].sum()),round(Nr[c].sum()),round(Nm[c].sum()))
# the two extra rows: are DE-only ids ribosomal?
extra=Dr.index.difference(Nr.index); print('DE-only gene ids (first 10):',list(extra[:10]))
full=pd.read_csv(d+'GLDS-246_rna_seq_differential_expression_rRNArm'+s,usecols=['ENSEMBL','SYMBOL','GENENAME'],index_col='ENSEMBL')
print(full.loc[extra[:10]].to_string())
# the 1,500 figure: differences for genes present in both after 'dropping' top diffs?
tot=dd.stack(); print('number of cells with |diff|>1500:',(tot>1500).sum(),'of',tot.size,'; genes with any |diff|>1500:',(dd.max(axis=1)>1500).sum(),'of',len(dd))
big=dd.max(axis=1).sort_values(ascending=False).head(8); print(pd.concat([big,full.loc[big.index,'SYMBOL']],axis=1).to_string())
# Count totals: reads; the ratio of column sums
cs_ratio=pd.Series({c:Dr[c].sum()/Nr[c].sum() for c in cs}); print('colsum ratio DE/NC quantiles',cs_ratio.quantile([0,.5,1]).round(3).to_dict())
# how do other counts files look: RSEM unnormalized rRNArm columns?
