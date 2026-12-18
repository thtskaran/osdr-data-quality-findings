# OSD-155: only 6 of the 95 raw arrays could be downloaded (NCBI very slow today). Spot-check: raw sex-gene values vs labels, and raw vs NASA normalised table.
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from vlib import *
P='external/verification/v1_blood_labels/parsed/raw23515_subset'
d=np.load(P+'_signal.npz'); sig=d['signal'].astype(float); gsm=list(d['gsm'])
pr=pd.read_csv(P+'_probes.tsv',sep='\t'); ar=pd.read_csv(P+'_arrays.tsv',sep='\t').set_index('gsm')
m=(pr.ControlType==0).values; pn=pr.ProbeName.values
X=pd.DataFrame(np.log2(np.maximum(sig[m],16.0)),index=pn[m],columns=gsm).groupby(level=0).mean()
r=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=r[0]
lab={x[1].split()[0]:(x[h.index('Characteristics[Donor]')],x[h.index('Characteristics[Sex]')],x[h.index('Factor Value[Absorbed Radiation Dose]')]) for x in r[1:]}
N=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False).drop_duplicates('ProbeName').set_index('ProbeName')
for g in gsm:
    nasa=N[g+' extract 1'].astype(float); com=X.index.intersection(nasa.index)
    rho=pd.Series(X.loc[com,g].values).corr(pd.Series(nasa.loc[com].values),method='spearman')
    print(g,'| ISA donor/sex/dose',lab[g],'| raw log2 RPS4Y1',round(X.loc['A_23_P259314',g],2),'XIST',round(X.loc[XIST_PROBE,g],2) if XIST_PROBE in X.index else 'NA','| barcode',ar.loc[g,'barcode'],ar.loc[g,'scan_date'],'| Spearman raw vs NASA normalised (all probes):',round(rho,4))
