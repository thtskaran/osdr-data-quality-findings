# N04: which label set do MHU-2 thymus samples follow? uses OSD-289 processed normalised counts (NASA pipeline).
import pandas as pd, numpy as np, itertools, re
d='data/OSD-289/GLDS-289_rna_seq_differential_expression_GLbulkRNAseq.csv'
df=pd.read_csv(d,usecols=lambda c:c in('SYMBOL',) or c.startswith('Mmus_'))
df=df.dropna(subset=['SYMBOL']).drop_duplicates('SYMBOL').set_index('SYMBOL')
cols=list(df.columns)
print(len(df),'genes',len(cols),'samples')
L=np.log2(df+1)
def grp(m,kind): return [c for c in cols if f'MHU{m}_' in c and (f'_{kind}_' in c)]
m1={'MG':grp(1,'FLT_uG'),'AG':grp(1,'FLT_1G'),'GC':grp(1,'GC_1G')}
m2n={'NASA_uG':grp(2,'FLT_uG'),'NASA_1G':grp(2,'FLT_1G'),'GC':grp(2,'GC_1G')}
print(m1);print(m2n)
# a-priori set: histone and cell-cycle genes (paper: reduced in flight, partly rescued by 1G)
hist=[g for g in L.index if re.match(r'^(Hist\d|H2a|H2b|H3[acf]|H4c|Hist)',g) or g in ('H2afx','H2afz')]
cc=['Mki67','Top2a','Ccnb1','Ccnb2','Ccna2','Cdk1','Pcna','Mcm2','Mcm3','Mcm4','Mcm5','Mcm6','Mcm7','Cenpe','Cenpf','Birc5','Aurkb','Plk1','Cdc20','Ube2c','Kif11','Kif23','Ccne1','E2f1','Rrm2','Tyms','Cdca8','Bub1','Ect2','Hmgb2','Stmn1','Tubb5']
cc=[g for g in cc if g in L.index]
print(len(hist),'histone genes',len(cc),'cell-cycle genes')
def score(genes,mission_cols):
    X=L.loc[genes,mission_cols]
    Z=X.sub(X.mean(1),axis=0)   # centre within mission over all 9 samples (removes mission effect)
    return Z.mean(0)
for name,g in (('histone',hist),('cellcycle',cc)):
    s1=score(g,sum(m1.values(),[])); s2=score(g,sum(m2n.values(),[]))
    print('==',name)
    print('MHU-1 (NASA labels = deposit labels) means: ',{k:round(s1[v].mean(),3) for k,v in m1.items()})
    print('   per-sample',{c[-12:]:round(x,3) for c,x in s1.items()})
    print('MHU-2 by NASA labels: ',{k:round(s2[v].mean(),3) for k,v in m2n.items()})
    print('   per-sample',{c[-12:]:round(x,3) for c,x in s2.items()})
# data-driven: MHU-1 MG-vs-AG-vs-flight profile: project MHU-2 flight samples
def tstat(a,b):
    A=L[a].values;B=L[b].values
    return (A.mean(1)-B.mean(1))/np.sqrt(A.var(1,ddof=1)/3+B.var(1,ddof=1)/3+1e-6)
# signature: genes down in MHU-1 flight vs GC (strong, replicable) ; rank by MG-AG
fl1=m1['MG']+m1['AG']
t_fl=tstat(fl1,m1['GC']); t_ma=tstat(m1['MG'],m1['AG'])
fl2=m2n['NASA_uG']+m2n['NASA_1G']
# flight effect in MHU-2 independent of labels
t_fl2=tstat(fl2,m2n['GC']); 
print('corr of flight-vs-GC t between missions (positive control for method)',np.corrcoef(t_fl,t_fl2)[0,1].round(3))
# for each MHU-2 flight sample: projection on MHU-1 (MG-AG) t-stat vector, after centring on MHU-2 flight mean
X=L[fl2]; X=X.sub(X.mean(1),axis=0)
proj=(X.mul(t_ma,axis=0)).sum(0)/np.sqrt((t_ma**2).sum())
print('projection on MHU-1 (MG minus AG) axis, higher = more MG-like:')
for c in fl2: print(' ',c,round(proj[c],2))
# exhaustive 20 partitions of 6 flight samples into 3/3: sum of projections on MG side
names=fl2
best=sorted(((sum(proj[list(S)]),S) for S in itertools.combinations(names,3)),reverse=True)
print('rank of NASA 1G triple in MG-likeness among 20 triples (1=most MG-like):',[i+1 for i,(v,S) in enumerate(best) if set(S)==set(m2n['NASA_1G'])])
print('rank of NASA uG triple:',[i+1 for i,(v,S) in enumerate(best) if set(S)==set(m2n['NASA_uG'])])
# positive control: same projection scheme applied within MHU-1 itself using leave-one-pair... (MHU-1 MG vs AG by its own axis is circular) -> use hist/cc instead
# negative control: random sample label permutations of MHU-1 flight samples give distribution of axis separation
rng=np.random.default_rng(1)
def sep(a,b):
    return abs(tstat(a,b)[np.isin(L.index,cc+hist)].mean())
print('MHU-1 MG vs AG |mean t| on histone+cell-cycle set:',round(sep(m1['MG'],m1['AG']),2),' MHU-1 flight vs GC:',round(sep(fl1,m1['GC']) if False else abs(tstat(fl1[:3]+fl1[3:],m1['GC'])[np.isin(L.index,cc+hist)].mean()),2))
for lab,(a,b) in {'MHU-2 NASA uG vs 1G':(m2n['NASA_uG'],m2n['NASA_1G'])}.items():
    t=tstat(a,b)[np.isin(L.index,cc+hist)]; print(lab,'mean t on set (neg = first group lower):',round(t.mean(),2))
t=tstat(m1['MG'],m1['AG'])[np.isin(L.index,cc+hist)]; print('MHU-1 MG vs AG mean t on set (neg=MG lower):',round(t.mean(),2))
