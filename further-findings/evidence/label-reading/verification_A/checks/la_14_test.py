# OSD-14: which RWV orientation behaves like LSMMG? Pre-stated: LSMMG (Crabbe 2010 abstract) up-regulates AlgU regulon
# (algU PA0762, algD PA3540, alg44 PA3542, algK PA3543, algX PA3544, algL PA3548, algA PA3551) and RPM resembles normal gravity.
# Test 1: mean log2 of alginate/AlgU genes per group. Test 2: Pearson r of per-gene group means (RPM vs H, RPM vs V) over all probesets.
import pandas as pd,numpy as np
f='data/OSD-14/GLDS-14_array_normalized_expression_probeset_GLmicroarray.csv'
d=pd.read_csv(f,usecols=lambda c:c in('ProbesetID','SYMBOL')or c.startswith('Paer'))
print(d['ProbesetID'].head(5).tolist(), len(d))
c=[x for x in d.columns if x.startswith('Paer')]
H=c[0:3];V=c[3:5];R=c[5:8]
print(H,V,R)
alg=['PA0762','PA3540','PA3542','PA3543','PA3544','PA3548','PA3551','PA3541','PA3545','PA3546','PA3547','PA3549','PA3550']
def pa(x):
    return str(x).split('_')[0]
sub=d[d['ProbesetID'].astype(str).map(lambda x:any(a in x for a in alg))]
print(sub[['ProbesetID']+c].round(2).to_string())
m=pd.DataFrame({'H':d[H].mean(1),'V':d[V].mean(1),'R':d[R].mean(1)})
print('log2 scale?',d[c].max().max())
print('all-gene r: R~H',m['R'].corr(m['H']),'R~V',m['R'].corr(m['V']),'H~V',m['H'].corr(m['V']))
dd=pd.DataFrame({'H-V':m.H-m.V,'R-V':m.R-m.V,'R-H':m.R-m.H})
print('corr of fold changes: (H-V) vs (R-V)',dd['H-V'].corr(dd['R-V']),' (V-H) vs (R-H)',(-dd['H-V']).corr(dd['R-H']))
# genes strongly changed H vs V
top=dd['H-V'].abs().sort_values(ascending=False).index[:200]
print('top200 |H-V| genes: mean R-V',dd.loc[top,'R-V'].abs().mean(),' mean R-H',dd.loc[top,'R-H'].abs().mean())
