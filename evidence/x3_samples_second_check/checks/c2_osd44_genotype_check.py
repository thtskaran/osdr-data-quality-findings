# Do the 12 arrays of OSD-44 behave like the described design (WT vs act2-3 mutant, flight vs ground, whole etiolated Arabidopsis seedlings)?
import pandas as pd, numpy as np
d='data/OSD-44/'
h=pd.read_csv(d+'GLDS-44_array_normalized_expression_probeset_GLmicroarray.csv',nrows=2); print(list(h.columns)[:14])
X=pd.read_csv(d+'GLDS-44_array_normalized_expression_probeset_GLmicroarray.csv',index_col=0)
ann=[c for c in X.columns if not c.startswith('Atha_')]; print('annotation cols',ann); S=[c for c in X.columns if c.startswith('Atha_')]
print(X.shape)
for col in ann:
    if X[col].astype(str).str.contains('AT3G18780').any(): acol=col
print('annotation column holding AT3G18780:',acol)
m=X[X[acol].astype(str).str.contains('AT3G18780')]
print(m[ann[:3]+S].round(2).T.to_string())
# organism check: Arabidopsis ATH1 probesets (AFFX) fine; chloroplast genes low in etiolated? 
# flight vs ground: heat-shock genes
for g in ['AT5G12020','AT1G53540','AT3G46230','AT4G25200']:
    m=X[X[acol].astype(str).str.contains(g)]
    if len(m): print(g, m[S].iloc[0].round(1).to_dict())
