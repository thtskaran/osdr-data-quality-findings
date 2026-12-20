import pandas as pd, numpy as np, gzip, io, itertools
from scipy import stats
R=''
d=pd.read_csv(R+'how-it-was-tested/lead-not-confirmed-OSD-43/checks/paper_probes_vs_nasa_geo.csv').set_index('probe')
de=pd.read_csv(R+'data/OSD-43/GLDS-43_array_differential_expression_GLmicroarray.csv',low_memory=False).set_index('ProbesetID')
cols=[c for c in de.columns if c.startswith('Ecol_')]
t=gzip.open(R+'downloads/sm.gz','rt').read().split('!series_matrix_table_begin')[1].split('!series_matrix_table_end')[0].strip()
g=pd.read_csv(io.StringIO(t),sep='\t',index_col=0);g.columns=[c.strip('"') for c in g.columns];g.index=[i.strip('"') for i in g.index]
gl=np.log2(g.clip(lower=1))
sg=np.sign(d.paper_log2_signed); P=d.index
out=[]
for k,(cs,ts) in enumerate([(c,t_) for c in itertools.combinations(range(4),3) for t_ in itertools.combinations(range(4),3)]):
    nl=de.loc[P,[cols[i] for i in [4+j for j in ts]]].values.mean(1)-de.loc[P,[cols[i] for i in cs]].values.mean(1)
    gG=np.log2(g.loc[P].iloc[:,[4+i for i in ts]].mean(1)/g.loc[P].iloc[:,list(cs)].mean(1))
    out.append((cs,ts,(np.sign(nl)==sg.values).sum(),(np.sign(gG)==sg.values).sum(),stats.spearmanr(nl,d.paper_log2_signed)[0],stats.spearmanr(gG,d.paper_log2_signed)[0]))
o=pd.DataFrame(out,columns=['ctrl','test','nasa_agree','geo_agree','nasa_rho','geo_rho'])
print(o.to_string())
# NASA raw p<0.05 and |log2|>=log2(1.5)?
b=de['Log2fc_(uG with clinorotation)v(1G on Earth)']; p=de['P.value_(uG with clinorotation)v(1G on Earth)']
print('NASA probes |log2fc|>=0.585 & raw p<0.05:',((b.abs()>=0.585)&(p<0.05)).sum(),' raw p<0.05:',(p<0.05).sum(),' |lfc|>=.585:',(b.abs()>=0.585).sum())
print('paper probes: NASA raw p<0.05',(d.nasa_rawp<0.05).sum())
# within-group sample variability: per-sample correlation across NASA cols and pairwise
print(de[cols].corr(method='spearman').round(3).to_string())
