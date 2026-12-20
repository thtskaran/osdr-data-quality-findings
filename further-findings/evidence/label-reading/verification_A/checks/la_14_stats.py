import pandas as pd,numpy as np
from scipy import stats
f='data/OSD-14/GLDS-14_array_normalized_expression_probeset_GLmicroarray.csv'
d=pd.read_csv(f,usecols=lambda c:c=='ProbesetID' or c.startswith('Paer')).set_index('ProbesetID')
H=d.iloc[:,0:3];V=d.iloc[:,3:5];R=d.iloc[:,5:8]
for g in ['PA0762_algU_at','PA3540_algD_at']:
    print(g,'H',H.loc[g].round(2).tolist(),'V',V.loc[g].round(2).tolist(),'RPM',R.loc[g].round(2).tolist())
    print('  Welch t V vs H:',stats.ttest_ind(V.loc[g],H.loc[g],equal_var=False), ' RPM vs H:',stats.ttest_ind(R.loc[g],H.loc[g],equal_var=False)[1].round(3),' RPM vs V:',stats.ttest_ind(R.loc[g],V.loc[g],equal_var=False)[1].round(3))
# fraction of 13 alginate-operon probesets higher in H than V, and in RPM than V / H
alg=[i for i in d.index if any(a in i for a in ['PA3540','PA3541','PA3542','PA3543','PA3544','PA3545','PA3546','PA3547','PA3548','PA3549','PA3550','PA3551'])]
mH,mV,mR=H.loc[alg].mean(axis=1),V.loc[alg].mean(axis=1),R.loc[alg].mean(axis=1)
print(len(alg),'alg operon probesets; H>V in',int((mH>mV).sum()),'; RPM>V in',int((mR>mV).sum()),'; RPM>H in',int((mR>mH).sum()))
# per-replicate distance of each RPM replicate (all-gene) to H and V centroids
for c in R.columns:
    print(c,'RMS dist to H centroid %.3f, to V centroid %.3f'%(np.sqrt(((R[c]-H.mean(axis=1))**2).mean()),np.sqrt(((R[c]-V.mean(axis=1))**2).mean())))
