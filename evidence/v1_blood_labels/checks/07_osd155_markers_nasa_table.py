# Positive-control analysis on OSD-155 (NASA normalised table) : which sex genes and dose genes behave as expected when labels are believed right?
import pandas as pd, numpy as np, csv
from scipy.stats import rankdata
T=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
samp=[c for c in T.columns if c.endswith('extract 1')]
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t'))
h=rows[0]; ix={k:h.index(k) for k in ['Characteristics[Donor]','Characteristics[Sex]','Characteristics[age]','Factor Value[Smoking Status]','Factor Value[Absorbed Radiation Dose]']}
meta=pd.DataFrame([{ 'sample':r[1],'donor':r[ix['Characteristics[Donor]']],'sex':r[ix['Characteristics[Sex]']],'age':r[ix['Characteristics[age]']],'smoker':r[ix['Factor Value[Smoking Status]']],'dose':float(r[ix['Factor Value[Absorbed Radiation Dose]']])} for r in rows[1:]]).set_index('sample')
print(meta.groupby('donor').size().describe())
print('donors',meta.donor.nunique(),'sex counts per array',meta.sex.value_counts().to_dict(),'doses',meta.dose.value_counts().to_dict())
X=T[samp].astype(float)
sym=T.SYMBOL
y=(meta.loc[samp,'sex']=='Male').values.astype(int)
def auc(v,y):
    r=rankdata(v); n1=y.sum(); n0=len(y)-n1
    return (r[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
cand=['XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','KDM5D','UTY','EIF1AY','ZFY','USP9Y','TXLNGY','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY']
out=[]
for i in np.where(sym.isin(cand))[0]:
    v=X.iloc[i].values
    if np.isnan(v).any(): continue
    out.append((sym.iloc[i],T.ProbeName.iloc[i],round(auc(v,y),3),round(v[y==1].mean(),2),round(v[y==0].mean(),2)))
print(pd.DataFrame(out,columns=['symbol','probe','AUC_male_high','mean_male','mean_female']).sort_values('AUC_male_high').to_string())
# sex genes: any labelled mismatch? score = mean Y probes (AUC>=.97) minus XIST
