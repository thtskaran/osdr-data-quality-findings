import pandas as pd, numpy as np
d='data/OSD-217/'
raw=pd.read_csv(d+'GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
nrm=pd.read_csv(d+'GLDS-217_rna_seq_Normalized_Counts.csv',index_col=0)
print(raw.shape, list(raw.columns))
# markers chosen from literature: leaf photosynthesis (LHCB1.3 CAB1 AT1G29930, LHCB2.1 AT2G05100, RBCS1A AT1G67090, RBCS3B AT5G38410, RBCS2B AT5G38420, CA1 AT3G01500, PSAK AT1G30380, CAB3 AT1G29910)
leaf=['AT1G29930','AT2G05100','AT1G67090','AT5G38410','AT5G38420','AT3G01500','AT1G30380','AT1G29910','AT1G29920']
# root: root-hair/ root-specific EXPA7 AT1G12560, EXPA18 AT1G62980, PRP3 AT3G62680, LRX1 AT1G12040, RHD6 AT1G66470, COBL9 AT5G49270, EXT? AT5G49080? RSL4 AT1G27740, PRP1 AT1G54970, ATH? , PGP4 AT2G47000
root=['AT1G12560','AT1G62980','AT3G62680','AT1G12040','AT5G49270','AT1G27740','AT1G54970','AT2G47000','AT5G22410']
def lg(df,g): 
    g=[x for x in g if x in df.index]; return np.log2(df.loc[g]+1)
cp=raw/raw.sum()*1e6
print('present leaf',[g for g in leaf if g in raw.index]); print('present root',[g for g in root if g in raw.index])
print('\nLog2 CPM mean per sample leaf-markers / root-markers (raw counts)')
L=np.log2(cp.loc[[g for g in leaf if g in cp.index]]+1).mean(); R=np.log2(cp.loc[[g for g in root if g in cp.index]]+1).mean()
print(pd.DataFrame({'leafmk':L,'rootmk':R,'diff':L-R}).round(2))
print('\nper-gene log2CPM')
print(np.log2(cp.loc[[g for g in leaf+root if g in cp.index]]+1).round(1).to_string())
# unbiased: PCA & correlation
x=np.log2(cp+1); x=x[(cp>1).sum(axis=1)>=6]
c=x.corr(method='spearman'); print('\nSpearman corr'); print(c.round(3).to_string())
u,s,vt=np.linalg.svd((x.T-x.T.mean()).values,full_matrices=False)
print('\nPC1,PC2 var',(s**2/(s**2).sum())[:3].round(3)); print(pd.DataFrame(u[:,:3]*s[:3],index=x.columns,columns=['PC1','PC2','PC3']).round(1))
# compare normalized vs raw ordering
print((nrm.columns==raw.columns).all())
