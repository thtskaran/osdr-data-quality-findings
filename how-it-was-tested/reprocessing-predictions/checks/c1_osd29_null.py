import pandas as pd, numpy as np, itertools
N=pd.read_csv('data/OSD-29/GLDS-29_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
cols=[c for c in N.columns if c.startswith('Mmus')]
cc="Ccna2 Ccnb1 Ccnb2 Cdk1 Cdc20 Cdc25c Plk1 Aurka Aurkb Mki67 Top2a Bub1 Bub1b Mad2l1 Kif11 Kif20a Birc5 Cenpa Cenpe Cenpf Ube2c Ccne1 Pcna Mcm2 Mcm5 E2f1 Cdc6 Nusap1 Ccnf Tpx2".split()
Nd=N[N.SYMBOL.isin(cc)]; L=np.log2(Nd[cols].astype(float).clip(lower=1)); L['S']=Nd.SYMBOL.values; L=L.groupby('S').mean()
k=[((L[a]-L[b])<0).sum() for a,b in itertools.permutations(cols,2)]
print('ordered pairs with >=28 of 28 genes negative:',sum(x>=28 for x in k),'of',len(k)); print(sorted(k))
