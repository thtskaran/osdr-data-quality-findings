import pandas as pd, numpy as np
d='data/OSD-217/'
n=pd.read_csv(d+'GLDS-217_rna_seq_Normalized_Counts.csv',index_col=0)
x=pd.concat([pd.read_excel(d+'GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx'),pd.read_excel(d+'GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx')]).drop_duplicates('GeneID').set_index('GeneID')
cols=[c for c in x.columns if c.startswith('X')]
g=x.index.intersection(n.index); print(len(g))
A=np.log2(x.loc[g,cols].astype(float)+1); B=np.log2(n.loc[g]+1)
C=pd.DataFrame({a:{b:np.corrcoef(A[a],B[b])[0,1] for b in B.columns} for a in cols})
pd.set_option("display.width",300); pd.set_option("display.max_columns",30); C.columns=[c[:3] for c in C.columns]; print(C.round(3)); A2=x.loc[g,cols].astype(float); B2=n.loc[g]; print(pd.DataFrame({a[:3]:{b:np.corrcoef(A2[a],B2[b])[0,1] for b in B2.columns} for a in cols}).round(3))
print('---- variants')
u=pd.read_csv(d+'GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
cpm=u/u.sum()*1e6
tg={'X02':'Atha_Ws_root_FLT_Rep1','X04':'Atha_Ws_root_FLT_Rep2','X06':'Atha_Ws_root_FLT_Rep3','X07':'Atha_Ws_leaf_GC_Rep1','X09':'Atha_Ws_leaf_GC_Rep2','X11':'Atha_Ws_leaf_GC_Rep3'}
xs={c[:3]:x.loc[g,c].astype(float) for c in cols}
for name,M in [('norm',n),('cpm',cpm),('lognorm',np.log2(n+1)),('logcpm',np.log2(cpm+1))]:
  for meth in ['pearson','spearman']:
    out=[]
    for k,v in tg.items():
        a=xs[k] if not name.startswith('log') else np.log2(xs[k]+1)
        out.append(round(pd.concat([a,M.loc[g,v]],axis=1).corr(method=meth).iloc[0,1],3))
    print(name,meth,out)
print('---- per table')
for f in ['GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx','GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx']:
    t=pd.read_excel(d+f).set_index('GeneID'); gg=t.index.intersection(n.index)
    for name,M in [('norm',n),('cpm',cpm)]:
        out=[round(np.corrcoef(t.loc[gg,k].astype(float),M.loc[gg,v])[0,1],3) for k,v in [(c,tg[c[:3]]) for c in cols if c[:3] in tg]]
        print(f[17:30],len(gg),name,out)
print('---- discrimination in root table (63 genes)')
t=pd.read_excel(d+'GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx').set_index('GeneID'); gg=t.index.intersection(n.index)
for k in ['X07_FT1.ROOT','X09_FT2.ROOT','X11_FT3.ROOT','X01_GC1.ROOT','X03_GC2.ROOT','X05_GC3.ROOT']:
    print(k,{c[8:]:round(np.corrcoef(t.loc[gg,k].astype(float),n.loc[gg,c])[0,1],3) for c in n.columns if 'FLT' in c or 'GC' in c and 'leaf' in c or 'root_GC' in c})
