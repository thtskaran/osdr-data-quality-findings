import numpy as np, pandas as pd
R=''
d=pd.read_csv(R+'data/OSD-14/GLDS-14_array_normalized_expression_probeset_GLmicroarray.csv')
print(d.shape); print(d[['SYMBOL','ProbesetID','count_SYMBOL_mappings']].head(5).to_string())
cols=[c for c in d.columns if c.startswith('Paer')]
H=[c for c in cols if 'RWV-H' in c]; V=[c for c in cols if 'RWV-V' in c]; P=[c for c in cols if 'RPoM' in c]
d=d.drop_duplicates('ProbesetID').set_index('ProbesetID')[cols]
d=d[d.index.str.startswith('PA')] if d.index.str.startswith('PA').any() else d
print('probesets',len(d),'range',d.values.min(),d.values.max())
# 1: RPM is "highly similar to NG" per the paper abstract. distance of RPM mean to H mean and V mean
mH,mV,mP=d[H].mean(axis=1),d[V].mean(axis=1),d[P].mean(axis=1)
rmsd=lambda a,b: float(np.sqrt(((a-b)**2).mean()))
print('RMSD RPM-H',rmsd(mP,mH),'RPM-V',rmsd(mP,mV),'H-V',rmsd(mH,mV))
print('corr of (V-H) with (P-H):',float(np.corrcoef(mV-mH,mP-mH)[0,1]))
# per-sample correlations on all probesets
print(d.corr().round(3).to_string())
# 2: alginate operon & algU: PA3540 algD, PA3541 alg8? (use ids present)
def probes(locus): return [i for i in d.index if i.startswith(locus)]
alg=['PA3540','PA3541','PA3542','PA3543','PA3544','PA3545','PA3546','PA3547','PA3548','PA3549','PA3550','PA3551','PA0762']
names={'PA3540':'algD','PA3541':'alg8','PA3542':'alg44','PA3543':'algK','PA3544':'algE','PA3545':'algG','PA3546':'algX','PA3547':'algL','PA3548':'algI','PA3549':'algJ','PA3550':'algF','PA3551':'algA','PA0762':'algU'}
tot=[]
for g in alg:
    ps=probes(g)
    for p in ps:
        v=float(d.loc[p,V].mean()-d.loc[p,H].mean()); tot.append(v)
        print(g,names[g],p,'V-H log2 =',round(v,2),'RPM-H',round(float(d.loc[p,P].mean()-d.loc[p,H].mean()),2))
print('mean V-H over alg locus probesets',np.mean(tot),'n',len(tot),'positive',sum(t>0 for t in tot))
# genome-wide control: fraction of probesets with V>H vs RPM>H
print('rank test genome-wide: n genes V>H',int((mV>mH).sum()),'of',len(mV))
# robustness: drop RPM rep3 (outlier, r=0.84-0.90 with all others)
P2=[c for c in P if 'Rep3' not in c]; mP2=d[P2].mean(axis=1)
print('without RPM rep3: RMSD RPM-H',rmsd(mP2,mH),'RPM-V',rmsd(mP2,mV))
# each RPM replicate: nearer to H or V (mean-profile RMSD)
for c in P: print(c,'RMSD to H',round(rmsd(d[c],mH),3),'to V',round(rmsd(d[c],mV),3))
# fraction of probesets for which RPM is nearer to H mean than to V mean
print('probesets nearer H than V (|P-H|<|P-V|):',int((abs(mP-mH)<abs(mP-mV)).sum()),'of',len(mP))
