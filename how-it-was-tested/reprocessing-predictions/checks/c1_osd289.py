import pandas as pd, numpy as np, itertools
from scipy import stats
V=pd.read_csv('data/OSD-289/GLDS-289_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
m1u=[c for c in V.columns if 'MHU1_FLT_uG' in c]; m1a=[c for c in V.columns if 'MHU1_FLT_1G' in c]
m2u=[c for c in V.columns if 'MHU2_FLT_uG' in c]; m2a=[c for c in V.columns if 'MHU2_FLT_1G' in c]
d1=V[m1u].mean(axis=1)-V[m1a].mean(axis=1)
t=stats.ttest_ind(V[m1u],V[m1a],axis=1,equal_var=False); p=pd.Series(t.pvalue,index=V.index).fillna(1)
expr=V.mean(axis=1)>=5
S=V.index[(p<0.01)&expr]; print('MHU-1 genes p<0.01 & expressed:',len(S),'of',expr.sum())
sets={'p<0.01':S,'top300|t|':pd.Series(np.abs(t.statistic),index=V.index)[expr].sort_values(ascending=False).head(300).index}
six=m2u+m2a
out=[]
for sname,G in sets.items():
    x=d1[G]
    def stat(A,B):
        d=V.loc[G,A].mean(axis=1)-V.loc[G,B].mean(axis=1); return stats.pearsonr(d,x)[0],stats.spearmanr(d,x)[0]
    nasa=stat(m2u,m2a); corr=stat(m2a,m2u)  # corrected: NASA '1G' triple is truly uG
    allp=[]
    for A in itertools.combinations(six,3):
        B=[s for s in six if s not in A]; allp.append((stat(list(A),B)[0],A))
    rs=np.array([a for a,_ in allp])
    rank_corr=int((rs>corr[0]+1e-12).sum())+1
    print(f'{sname}: n genes {len(G)}; NASA labels r={nasa[0]:+.3f} (rho {nasa[1]:+.3f}); corrected r={corr[0]:+.3f} (rho {corr[1]:+.3f}); corrected rank among 20 splits: {rank_corr} (1 = most positive); NASA rank {int((rs>nasa[0]+1e-12).sum())+1}')
    print('  all 20 r:',np.round(sorted(rs),3))
    out.append((sname,len(G),nasa[0],nasa[1],corr[0],corr[1],rank_corr))
    # control: MHU-1 itself split-half? use MHU-2 ground control vs flight 1G as unrelated axis
pd.DataFrame(out,columns=['gene_set','n_genes','r_NASA','rho_NASA','r_corrected','rho_corrected','rank_corrected_of_20']).to_csv('how-it-was-tested/reprocessing-predictions/checks/c1_osd289.csv',index=False)
# robustness: leave-one-MHU1-sample-out gene sets
res=[]
for drop in m1u+m1a:
    u=[c for c in m1u if c!=drop]; a=[c for c in m1a if c!=drop]
    tt=stats.ttest_ind(V[u],V[a],axis=1,equal_var=False); pp=pd.Series(np.nan_to_num(tt.pvalue,nan=1),index=V.index)
    G=V.index[(pp<0.01)&expr]; x=V.loc[G,u].mean(axis=1)-V.loc[G,a].mean(axis=1)
    c=stats.pearsonr(V.loc[G,m2a].mean(axis=1)-V.loc[G,m2u].mean(axis=1),x)[0]; res.append((drop,len(G),c))
print('leave-one-out of MHU-1 samples: corrected r',[round(r[2],3) for r in res],'; sets',[r[1] for r in res])
