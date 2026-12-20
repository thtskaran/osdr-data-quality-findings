# What the exchange does to NASA's published contrasts, and what correct labels give (own quick t-test on quantile-normalised raw PM values).
import pandas as pd, numpy as np
from scipy import stats
from statsmodels.stats.multitest import multipletests
OUT='third-batch/checks/'
de=pd.read_csv('data/OSD-3/GLDS-3_array_differential_expression_GLmicroarray.csv',low_memory=False)
lc=[c for c in de.columns if c.startswith('Adj.p.value_')]
rows=[]
for c in lc:
    k=c.replace('Adj.p.value_','')
    rows.append((k,int((de[c]<0.05).sum())))
print('NASA table: probesets with adj.p<0.05 per contrast'); 
for k,n in rows: print(' ',n,k)
LL='(third instar larva stage & Space Flight)v(third instar larva stage & Ground Control)'; AA='(adult & Space Flight)v(adult & Ground Control)'
E=pd.read_csv(OUT+'l1_b_raw_probeset_log2_by_gsm.csv',index_col=0); E.columns=[int(c) for c in E.columns]
lf=[588931+i for i in range(6)]; lc_=[588940+i for i in range(6)]; af=[588937,588938,588939]; ac=[588946,588947,588948]
dl=E[lf].mean(axis=1)-E[lc_].mean(axis=1); da=E[af].mean(axis=1)-E[ac].mean(axis=1)
pl=stats.ttest_ind(E[lf],E[lc_],axis=1).pvalue; pa=stats.ttest_ind(E[af],E[ac],axis=1).pvalue
fl=multipletests(np.nan_to_num(pl,nan=1),method='fdr_bh')[1]; fa=multipletests(np.nan_to_num(pa,nan=1),method='fdr_bh')[1]
print('\nOwn t-test on raw values with GEO labels (BH over %d probesets): larval FL v GL  FDR<0.05: %d ; adult F1 v G1 FDR<0.05: %d'%(len(E),(fl<0.05).sum(),(fa<0.05).sum()))
nasa=de.drop_duplicates('ProbesetID').set_index('ProbesetID')
x=pd.DataFrame({'raw_larva':dl,'raw_adult':da})
x['nasa_larva_FLTvGC']=nasa['Log2fc_'+LL]; x['nasa_adult_FLTvGC']=nasa['Log2fc_'+AA]
x=x.dropna()
for a in ('nasa_larva_FLTvGC','nasa_adult_FLTvGC'):
    for b in ('raw_larva','raw_adult'):
        print('corr(%s, %s) = %.3f'%(a,b,np.corrcoef(x[a],x[b])[0,1]))
# the paper's reported genes: FDR in own test
import json
pv=json.load(open(OUT+'paper_table_values.json'))
sig=0;tot=0
ps=pd.Series(fl,index=E.index)
for g,p in pv['probes'].items():
    m=[q for q in E.index if q.startswith(str(p)+'_')]
    if m: tot+=1; sig+= ps[m[0]]<0.05
print('paper genes (36 probesets) with own FDR<0.05 under GEO labels: %d of %d'%(sig,tot))
