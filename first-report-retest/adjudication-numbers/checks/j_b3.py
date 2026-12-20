# B3 / OSD-236 (63 quadriceps samples, older-pipeline table GLDS-236_rna_seq_Unnormalized_Counts.csv).
# Rule before running: liver share = summed raw counts of 16 liver genes (non-plant-1 liver set, Ensembl ids by symbol from the OSD-379 table) / all counts; Alb raw and CPM also listed.
# Tabulate the number of samples above thresholds, and where M2 and the next samples stand.
import pandas as pd, numpy as np
R='data/'
u=pd.read_csv(R+'OSD-236/GLDS-236_rna_seq_Unnormalized_Counts.csv',index_col=0)
de=pd.read_csv(R+'OSD-379/GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')
LIV='Alb Apoa1 Apoa2 Apoc3 Apoh Fga Fgb Fgg Ahsg Serpina1a Serpina1b Serpina1c Serpina1e Hp Cyp2e1 Mup3'.split()
ids=[i for i in de.index[de.SYMBOL.isin(LIV)] if i in u.index]
print('table',u.shape,'liver genes found',len(ids),'index sample',list(u.index[:2]))
tot=u.sum(); alb=u.loc['ENSMUSG00000029368']
t=pd.DataFrame({'alb_raw':alb,'alb_cpm':alb/tot*1e6,'liver_share_pct':u.loc[ids].sum()/tot*100}).sort_values('alb_raw',ascending=False)
t.round(2).to_csv('first-report-retest/adjudication-numbers/checks/j_b3_table.csv')
print(t.head(12).round(2).to_string())
print('Alb raw median',alb.median(),'; n >100000:',int((alb>1e5).sum()),'; n >10000:',int((alb>1e4).sum()),'; n>50000',int((alb>5e4).sum()))
for th in (0.5,1,2,5): print('liver share >=',th,'%:',int((t.liver_share_pct>=th).sum()))
