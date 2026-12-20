# Study 2b: OSD-29. NASA's probeset table columns (named by NASA's sample) vs GEO depositors' matrix (named by GSM).
import pandas as pd, numpy as np, gzip
from scipy import stats
N=pd.read_csv('data/OSD-29/GLDS-29_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
G=pd.read_csv('downloads/GSE17696_matrix.txt.gz',sep='\t',comment='!',quotechar='"')
G=G.set_index(G.columns[0]); G.index=G.index.astype(str); N['ProbesetID']=N['ProbesetID'].astype(str)
cols=[c for c in N.columns if c.startswith('Mmus')]
Nn=N.drop_duplicates('ProbesetID').set_index('ProbesetID')
common=Nn.index.intersection(G.index); print('common probe sets',len(common))
print('NASA values scale (median):',Nn[cols].median().round(1).to_dict(), ' GEO median:',G.median().round(1).to_dict())
lN=np.log2(Nn.loc[common,cols].astype(float).clip(lower=1)); lG=np.log2(G.loc[common].clip(lower=1))
C=pd.DataFrame({g:[stats.spearmanr(lN[c],lG[g])[0] for c in cols] for g in G.columns},index=cols)
print(C.round(3).to_string()); C.to_csv('how-it-was-tested/reprocessing-predictions/checks/c1_osd29_nasa_col_vs_geo_gsm.csv')
best=C.idxmax(axis=1); print('best-matching GSM per NASA column:'); print(best.to_string())
# truth: GEO sample type
truth={'GSM424746':'FLT_1G_not-ind','GSM424747':'FLT_uG_not-ind','GSM424837':'VIV_not-ind','GSM424838':'FLT_1G_os-ind','GSM424839':'FLT_uG_os-ind','GSM424841':'GC_not-ind','GSM424843':'GC_os-ind','GSM424851':'VIV_os-ind'}
cc="Ccna2 Ccnb1 Ccnb2 Cdk1 Cdc20 Cdc25c Plk1 Aurka Aurkb Mki67 Top2a Bub1 Bub1b Mad2l1 Kif11 Kif20a Birc5 Cenpa Cenpe Cenpf Ube2c Ccne1 Pcna Mcm2 Mcm5 E2f1 Cdc6 Nusap1 Ccnf Tpx2".split()
Nd=N[N.SYMBOL.isin(cc)].copy(); print('cell-cycle genes found',Nd.SYMBOL.nunique(),'of',len(cc),'probe sets',len(Nd))
L=np.log2(Nd[cols].astype(float).clip(lower=1)); L['SYMBOL']=Nd.SYMBOL.values; L=L.groupby('SYMBOL').mean()
def pair(a,b): return (L[a]-L[b])
# NASA labels as given
nm=lambda s:'Mmus_C57-6CR_BMSC_'+s
res=[]
for lab,(ni,ind) in {'not-induced':('not-ind','not'),'induced':('os-ind','os')}.items():
    uG=nm('FLT_uG_'+ni)
    # NASA assignment: the 'ground' column named by NASA
    d_nasa=pair(uG,nm('GC_'+ni))
    # corrected: the ground column holds the array that GEO calls GC for that induction state; find NASA column whose file is GEO's GC
    # file GSM per NASA row (runsheet): FLT_1G_os<-841, GC_not<-843, GC_os<-838
    gsm_of={nm('FLT_1G_os-ind'):'GSM424841',nm('GC_not-ind'):'GSM424843',nm('GC_os-ind'):'GSM424838'}
    true_gc={'not-ind':'GSM424841','os-ind':'GSM424843'}[ni]
    col=[c for c in cols if gsm_of.get(c,None)==true_gc][0]
    d_corr=pair(uG,col)
    for nme,d,c in (('NASA',d_nasa,nm('GC_'+ni)),('corrected',d_corr,col)):
        print(f'{lab:12s} {nme:9s} ground column={c.split("BMSC_")[1]:16s} mean log2(uG-ground) over set = {d.mean():+.3f}; negative in {(d<0).sum()}/{len(d)} genes; sign test p={stats.binomtest(int((d<0).sum()),len(d),0.5).pvalue:.4f}')
        res.append((lab,nme,c,d.mean(),int((d<0).sum()),len(d)))
pd.DataFrame(res,columns=['pair','assignment','ground_column','mean_log2','n_neg','n_genes']).to_csv('how-it-was-tested/reprocessing-predictions/checks/c1_osd29_cellcycle.csv',index=False)
# null: mean cell-cycle difference between random pairs of arrays (all 56 ordered pairs of 8 arrays)
import itertools
nul=[(L[a]-L[b]).mean() for a,b in itertools.permutations(cols,2)]
print('null (all 56 ordered array pairs) mean-set diff: sd %.3f, min %.3f max %.3f'%(np.std(nul),min(nul),max(nul)))
# all contrasts uG v every other array, under corrected identity (use GEO matrix directly)
LG=np.log2(G.clip(lower=1)); idg=pd.read_csv('downloads/GSE17696_matrix.txt.gz',sep='\t',comment='!',quotechar='"').iloc[:,0].astype(str)
LG.index=idg.values
sym=Nn['SYMBOL'].reindex(LG.index); m=sym.isin(cc); LGc=LG[m.values].copy(); LGc['S']=sym[m].values; LGc=LGc.groupby('S').mean()
print('GEO depositor matrix, same set (%d genes):'%len(LGc))
for ni,(u,g) in {'not-induced':('GSM424747','GSM424841'),'induced':('GSM424839','GSM424843')}.items():
    d=LGc[u]-LGc[g]; print(ni,'uG-GC mean %.3f negative %d/%d'%(d.mean(),(d<0).sum(),len(d)))
d=LGc['GSM424839']-LGc['GSM424838']; print('induced uG - flight1g (what NASA labels the pair): mean %.3f neg %d/%d'%(d.mean(),(d<0).sum(),len(d)))
