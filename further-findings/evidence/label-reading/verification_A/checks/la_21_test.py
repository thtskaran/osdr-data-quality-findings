# OSD-21: is 'Space Flight' (GSM266053-56) the unloaded group? Compare log2 fold change (flight - ground) with (HLU - control) from the same laboratory/series.
# If NASA labels are right the two fold-change vectors correlate positively over genes; if flight/ground were swapped negatively.
import pandas as pd,numpy as np
f='data/OSD-21/GLDS-21_array_normalized_expression_probeset_GLmicroarray.csv'
d=pd.read_csv(f)
c=[x for x in d.columns if x.startswith('Mmus')]
print(len(d),c[:3])
def grp(s): return [x for x in c if s in x]
G=d[grp('_GC_')].mean(axis=1);F=d[grp('_FLT_')].mean(axis=1)
ctrl=d[grp('_CTRL_')].mean(axis=1);hlu=d[[x for x in c if x.endswith(tuple('HLU_Rep'+str(i) for i in range(1,6)))]].mean(axis=1)
print('n per group', len(grp('_GC_')),len(grp('_FLT_')),len(grp('_CTRL_')),len([x for x in c if '_HLU_Rep' in x]))
hlu=d[[x for x in c if '_HLU_Rep' in x]].mean(axis=1)
fl=F-G; hl=hlu-ctrl
print('Pearson r of (FLT-GC) vs (HLU-CTRL):',round(fl.corr(hl),3),' Spearman:',round(fl.corr(hl,method='spearman'),3))
top=hl.abs().sort_values(ascending=False).index[:300]
print('top 300 HLU genes: Pearson',round(fl[top].corr(hl[top]),3))
ann=[x for x in d.columns if x in('SYMBOL','ProbesetID')]
for g in('Fbxo32','Trim63','Mstn','Cdkn1a'):
    m=d[d.get('SYMBOL','')==g] if 'SYMBOL' in d else None
    if m is not None and len(m): print(g,'FLT-GC=%.2f HLU-CTRL=%.2f'%(fl[m.index].mean(),hl[m.index].mean()))
