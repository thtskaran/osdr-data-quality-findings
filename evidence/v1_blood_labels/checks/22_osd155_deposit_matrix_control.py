# OSD-155 control using the ORIGINAL GEO deposit (GSE23515 series matrix: sample labels incl. donor id as deposited, and the authors' processed values).
import sys, os, gzip, io, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from sklearn.metrics import adjusted_rand_score
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
f='external/verification/v1_blood_labels/geo/GSE23515_series_matrix.txt.gz'
hdr={}; chars=[]; table=[]
with gzip.open(f,'rt') as fh:
    intable=False
    for line in fh:
        line=line.rstrip('\n').replace('\r','')
        if line.startswith('!series_matrix_table_begin'): intable=True; continue
        if line.startswith('!series_matrix_table_end'): break
        if intable: table.append(line)
        elif line.startswith('!Sample_geo_accession'): hdr['gsm']=[x.strip('"') for x in line.split('\t')[1:]]
        elif line.startswith('!Sample_title'): hdr['title']=[x.strip('"') for x in line.split('\t')[1:]]
        elif line.startswith('!Sample_characteristics_ch1'): chars.append([x.strip('"') for x in line.split('\t')[1:]])
L=pd.DataFrame({'gsm':hdr['gsm'],'title':hdr['title']})
for row in chars:
    k=row[0].split(': ')[0]; L[k]=[x.split(': ',1)[1] for x in row]
L=L.set_index('gsm'); print('GEO GSE23515 samples',len(L)); print(L.head(3).to_string())
T=pd.read_csv(io.StringIO('\n'.join(table)),sep='\t',quoting=3); T.columns=[c.strip('"') for c in T.columns]; T['ID_REF']=T.ID_REF.str.strip('"')
T=T.set_index('ID_REF'); T=T[~T.index.duplicated()]
nasa=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',usecols=['ProbeName','SYMBOL'],low_memory=False).drop_duplicates('ProbeName').set_index('ProbeName').SYMBOL
keepcols=[c for c in T.columns if c in L.index]; T=T[keepcols].astype(float)
inNASA=[g for g in keepcols if g+' extract 1' in set(pd.read_csv('data/OSD-155/GLDS-155_array_SampleTable_GLmicroarray.csv')['sample'])]
print('arrays in GEO matrix',len(keepcols),'; present in NASA OSD-155 table',len(inNASA),'; GEO arrays not in NASA:',[g for g in keepcols if g not in inNASA])
floor=np.nanpercentile(T.values,0.5); print('NaN (below-background in authors processed values) filled with',round(floor,2)); frac=T.isna().mean(axis=1)
Qall=T.fillna(floor); Q=Qall.loc[frac<0.1]; symb=nasa.reindex(Q.index)
L=L.loc[Q.columns]; L['dose']=L['radiation dose'].str.replace('Gy','').astype(float); L['sexl']=L['gender']
Ysc=Qall.loc[Y_LIST].mean(axis=0).values; xist=Qall.loc[XIST_PROBE].values; call,(ty,gy,tx,gx)=sex_call(Ysc,xist); L['sex_genes']=call
print('GEO labels vs genes:'); print(pd.crosstab(L.sexl,L.sex_genes)); print('gaps Y,XIST',round(gy,2),round(gx,2))
ds,_=dose_score(Q,symb); L['ds']=ds.values
mono=0
for d,g in L.groupby('donor'):
    g=g.sort_values('dose'); mono+=(np.diff(g.ds.values)>0).all()
print('donors with strictly increasing dose score over labelled doses:',mono,'of',L.donor.nunique())
# does donor label agree with sex label? (each donor single sex)
print('donors with a single sex label:',int((L.groupby('donor').sexl.nunique()==1).sum()),'of',L.donor.nunique())
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','SMCY','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
M=Q.values[~symb.isin(bad_sym).values]; dv=[0.0,0.1,0.5,2.0]
def sizes_fn(n):
    k=int(np.ceil(n/4)); return [4]*(k-1)+[n-4*(k-1)]
grp,di,post=reconstruct(M,ds.values,call,sizes_fn,dv,restarts=40,rounds=3)
L['rec']=grp; L['dose_inf']=np.array(dv)[di]
print('label-free reconstruction on the GEO deposit values: donor ARI',round(adjusted_rand_score(L.donor,L.rec),4),'; dose accuracy',round((L.dose_inf==L.dose).mean(),3))
L.to_csv(OUT+'22_osd155_geo_deposit_control.csv')
