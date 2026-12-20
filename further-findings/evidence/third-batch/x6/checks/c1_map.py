import pandas as pd, numpy as np
nasa=pd.read_csv('data/OSD-3/GLDS-3_array_normalized_expression_probeset_GLmicroarray.csv')
ncols=[c for c in nasa.columns if c.startswith('Dmel')]
geo=pd.read_csv('downloads/GSE23880_series_matrix.txt.gz',sep='\t',comment='!',index_col=0)
geo.columns=[c.strip('"') for c in geo.columns]
geo.index=[i.strip('"') for i in geo.index]
print(geo.shape)
n=nasa.drop_duplicates('ProbesetID').set_index('ProbesetID')
common=n.index.intersection(geo.index); print('common probesets',len(common))
N=n.loc[common,ncols]; G=geo.loc[common]
short=lambda c:c.replace('Dmel_Hml-GAL4-UAS-GFP_wo_','')
C=pd.DataFrame({short(a):{b:np.corrcoef(N[a],G[b])[0,1] for b in G.columns} for a in ncols})
best=C.idxmax(); print('NASA processed-table column -> best-correlated GEO sample (r)')
res=pd.DataFrame({'best_GSM':best,'r':C.max(),'second_r':C.apply(lambda x:x.sort_values().iloc[-2])})
# runsheet GSM
rs=pd.read_csv('data/OSD-3/GLDS-3_array_microarray_v0_runsheet.csv')
m={short(a):b for a,b in zip(rs['Sample Name'],rs['Array Data File Name'].str.extract(r'(GSM\d+)')[0])}
res['runsheet_GSM']=[m[i] for i in res.index]
res['agree']=res.best_GSM==res.runsheet_GSM
# GEO truth
def truth(g):
    k=int(g[3:])-588931
    stage='larva' if k<6 or 9<=k<15 else 'adult'
    grp='FLT' if k<9 else 'GC'
    return grp+'_'+stage
res['GEO_truth_of_that_GSM']=[truth(g) for g in res.best_GSM]
res['NASA_label']=[('FLT' if i.startswith('FLT') else 'GC')+'_'+('larva' if 'Larva' in i else 'adult') for i in res.index]
res['stage_ok']=[a.split('_')[1]==b.split('_')[1] for a,b in zip(res.GEO_truth_of_that_GSM,res.NASA_label)]
res['group_ok']=res.GEO_truth_of_that_GSM==res.NASA_label
pd.set_option('display.width',250); print(res.round(4))
print('columns whose underlying array differs from NASA label: stage',(~res.stage_ok).sum(),' stage+group',(~res.group_ok).sum())
res.round(4).to_csv('third-batch/x6/checks/c1_column_to_GSM.csv')
# BLIND stage call on GEO matrix, markers fixed earlier (probesets for Yp1-3 and Lsp/Lcp via NASA annotation)
sym=n.SYMBOL
def ps(g): 
    return [p for p in common if sym[p]==g]
yolk=[p for g in ['Yp1','Yp2','Yp3'] for p in ps(g)]
lar=[p for g in ['Lsp1alpha','Lsp1beta','Lsp1gamma','Lsp2','Lcp1','Lcp2','Lcp3','Lcp4','Fbp1'] for p in ps(g)]
blind=pd.DataFrame({'yolk':G.loc[yolk].mean(),'larval':G.loc[lar].mean()}); blind['score']=blind.larval-blind.yolk
blind['yolk_call']=np.where(blind.yolk>8,'adult','larva')
blind['GEO_stage']=['larva' if (k<6 or 9<=k<15) else 'adult' for k in range(18)]
print(blind.round(2)); print('blind calls disagree with GEO labels:',(blind.yolk_call!=blind.GEO_stage).sum())
blind.round(3).to_csv('third-batch/x6/checks/c1_blind_GEO_matrix_stage.csv')
# unsupervised: hierarchical clustering on GEO matrix, top variable probesets
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import pdist
for name,M in [('GEO matrix',G),('NASA table',N)]:
    X=M.loc[M.var(axis=1).sort_values().index[-2000:]]
    X=X.sub(X.mean(axis=1),axis=0).T
    Z=linkage(X.values,'ward')
    print(name,'3 clusters',dict(zip(X.index,fcluster(Z,3,'maxclust'))))
    print(name,'4 clusters',dict(zip(X.index,fcluster(Z,4,'maxclust'))))
