import pandas as pd, numpy as np
f='data/OSD-217/GLDS-217_rna_seq_differential_expression.csv'
h=pd.read_csv(f,nrows=0).columns.tolist()
cons=[c.split('Adj.p.value_')[1] for c in h if c.startswith('Adj.p.value_')]
print(len(cons),'contrasts'); 
use=['Adj.p.value_'+c for c in cons]+['Log2fc_'+c for c in cons]
D=pd.read_csv(f,usecols=[h[0]]+use)
print('contrast | genes adj.p<0.05 and |log2FC|>1 | median |log2FC| of those')
for c in cons:
    q=D['Adj.p.value_'+c]; l=D['Log2fc_'+c]; s=(q<0.05)&(l.abs()>1)
    flag=''
    if ('(root & Space Flight)v(root & Ground Control)' in c) or ('(root & Ground Control)v(root & Space Flight)' in c) or ('(leaf & Space Flight)v(leaf & Ground Control)' in c) or ('(leaf & Ground Control)v(leaf & Space Flight)' in c): flag='  <-- NASA "flight vs ground within organ" contrast'
    print(f'{c} | {int(s.sum())} | {l[s].abs().median() if s.sum() else float("nan"):.2f}{flag}')
