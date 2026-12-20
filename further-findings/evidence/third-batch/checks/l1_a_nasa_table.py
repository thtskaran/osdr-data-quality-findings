import pandas as pd, numpy as np
D='data/OSD-3/'
de=pd.read_csv(D+'GLDS-3_array_differential_expression_GLmicroarray.csv',low_memory=False)
cols=[c for c in de.columns if c.startswith('Log2fc_')]
print([c for c in cols if 'third instar larva stage & Space Flight' in c and 'third instar larva stage & Ground' in c])
# paper table genes (symbol, paper FC flight/ground, direction)
paper={'He':0.29,'l(3)mbn':0.53,'Pxn':0.72,'Pvf2':0.69,'lz':0.74,'Sr-CI':0.63,'Sr-CIV':0.56,'Dscam':0.79,'Lectin-galC1':0.60,'TepI':0.25,'TepII':0.76,'GNBP3':0.67,'PGRP-SB1':0.31,'PGRP-SA':0.62,'PGRP-LA':0.74,'PGRP-LF':0.68,'PGRP-SC2':1.41,'imd':0.80,'spz':0.72,'SPE':1.49,'spheroide':1.90,'Ect4':1.44,'CalpA':1.49,'dl':0.60,'Mtk':0.16,'AttD':0.42,'AttC':0.24,'Drs':0.57,'AttA':0.14,'Dro':0.70,'Thor':0.78,'TotA':0.12,'TotC':0.36,'LysX':0.14,'LysP':0.52,'Bc':0.29}
# also by probeset id in the paper (Probe #): use probeset <id>_at / _s_at / _x_at
probes={'He':1640654,'l(3)mbn':1633919,'Pxn':1640097,'Pvf2':1630642,'lz':1633299,'Sr-CI':1631821,'Sr-CIV':1624817,'Dscam':1637619,'Lectin-galC1':1633378,'TepI':1637734,'TepII':1630067,'GNBP3':1635470,'PGRP-SB1':1636490,'PGRP-SA':1628884,'PGRP-LA':1625486,'PGRP-LF':1633145,'PGRP-SC2':1629118,'imd':1637332,'spz':1641068,'SPE':1634848,'spheroide':1624578,'Ect4':1632067,'CalpA':1628628,'dl':1623415,'Mtk':1627613,'AttD':1631475,'AttC':1641419,'Drs':1635189,'AttA':1625124,'Dro':1631697,'Thor':1635900,'TotA':1635549,'TotC':1639323,'LysX':1632720,'LysP':1636767,'Bc':1635494}
import json; json.dump({'paper':paper,'probes':probes},open('third-batch/checks/paper_table_values.json','w'))
de['pid']=de['ProbesetID'].astype(str).str.extract(r'^(\d+)_')[0]
cl='Log2fc_(third instar larva stage & Space Flight)v(third instar larva stage & Ground Control)'
cr='Log2fc_(third instar larva stage & Ground Control)v(third instar larva stage & Space Flight)'
print('cols present',cl in de.columns, cr in de.columns)
print(de[cl].describe())
rows=[]
for g,p in probes.items():
    s=de[de.pid==str(p)]
    for _,r in s.iterrows():
        rows.append((g,r.ProbesetID,r.SYMBOL,paper[g],np.log2(paper[g]),r.get(cl),r.get(cr),r.get('Adj.p.value_(third instar larva stage & Space Flight)v(third instar larva stage & Ground Control)')))
t=pd.DataFrame(rows,columns=['paper_gene','probeset','nasa_symbol','paper_FC_flt_over_gc','paper_log2FC','nasa_log2fc_FLTvGC','nasa_log2fc_GCvFLT','nasa_adjp'])
t.to_csv('third-batch/checks/l1_a_paper_vs_nasa.csv',index=False)
pd.set_option('display.width',250); print(t.round(3).to_string())
print('n probesets matched',len(t),'genes',t.paper_gene.nunique())
from scipy import stats
print('pearson paper log2 vs nasa FLTvGC',stats.pearsonr(t.paper_log2FC,t.nasa_log2fc_FLTvGC), 'spearman',stats.spearmanr(t.paper_log2FC,t.nasa_log2fc_FLTvGC))
print('sign agree',(np.sign(t.paper_log2FC)==np.sign(t.nasa_log2fc_FLTvGC)).mean(), 'n',len(t))
print('nasa adjp min',t.nasa_adjp.min())
