# B2 / OSD-379 (141 liver samples). Rules stated before running; no thresholds changed after seeing results.
# Per sample: (1) Acta1 raw RSEM count; (2) skeletal-muscle read share = sum of raw counts of 12 muscle genes (non-plant-1 set) / all counts;
# (3) model muscle fraction from the earlier x2 marker-ratio estimate (tibialis reference), read from its saved csv.
# Counts of samples at each threshold are tabulated; the reconciliation is that the four published counts are counts at different thresholds of different quantities.
import pandas as pd, numpy as np
D='data/OSD-379/'
u=pd.read_csv(D+'GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
de=pd.read_csv(D+'GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')
MUS='Acta1 Ckm Myh1 Myh2 Myh4 Myl1 Mylpf Tnnt3 Tnni2 Tnnc2 Actn3 Atp2a1'.split()
ids=de.index[de.SYMBOL.isin(MUS)]
share=u.loc[ids.intersection(u.index)].sum()/u.sum()*100
a=u.loc['ENSMUSG00000031972']
fr=pd.read_csv('x2_tissue_second_check/checks/out/muscle_fraction_all_379.csv',index_col=0).iloc[:,0]*100
t=pd.DataFrame({'acta1_raw':a,'muscle_share_pct':share,'model_fraction_pct':fr}).sort_values('acta1_raw',ascending=False)
t.round(3).to_csv('first-report-retest/adjudication-numbers/checks/j_b2_table.csv')
print(len(t),'samples; muscle genes found',len(ids))
print('Acta1 raw: median',a.median(),'q75',a.quantile(.75),'q90',a.quantile(.9),'n<=10',int((a<=10).sum()),'n<=100',int((a<=100).sum()),'n>10000',int((a>10000).sum()),'n>1000',int((a>1000).sum()),'n>100',int((a>100).sum()))
for th in (0.05,0.1,0.2,0.5,1,2): print('read share >=',th,'%:',int((share>=th).sum()))
for th in (1,2,5,10): print('model fraction >=',th,'%:',int((fr>=th).sum()))
print(t.head(22).round(2).to_string())
print('samples with Acta1>10000 but share<0.5%:',t[(t.acta1_raw>10000)&(t.muscle_share_pct<0.5)].index.tolist())
