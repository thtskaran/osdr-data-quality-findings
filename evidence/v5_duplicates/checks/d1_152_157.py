# V5-D containment check: OSD-152 (50 arrays) vs OSD-157 G4112A (50 arrays, file names carry the older GSM id)
import pandas as pd,numpy as np,re
rs=pd.read_csv('data/OSD-157/GLDS-157_array_OSD-157_microarray_v0_G4112A_runsheet.csv')
m={}
for s,f in zip(rs['Sample Name'],rs['Array Data File Name']):
    mm=re.search(r'_(GSM\d+)_(GSM\d+)\.txt',f)
    m[s]=mm.group(2) if mm else None
print("157 G4112A samples with an embedded older GSM id in the array file name:",sum(v is not None for v in m.values()),"of",len(m))
r152=pd.read_csv('data/OSD-152/GLDS-152_array_microarray_v0_runsheet.csv')
old=set(r152['Hybridization Assay Name'])
print("152 GSMs:",len(old),"; embedded ids found among 152 GSMs:",len(set(m.values())&old),"; unique embedded:",len(set(m.values())))
a=pd.read_csv('data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv')
b=pd.read_csv('data/OSD-157/GLDS-157_array_normalized_expression_G4112A_GLmicroarray.csv')
print(a.shape,b.shape)
a=a.drop_duplicates('ProbeName').set_index('ProbeName');b=b.drop_duplicates('ProbeName').set_index('ProbeName')
common=a.index.intersection(b.index);print("probes common",len(common),"of",len(a),len(b))
res=[]
for new,oldg in m.items():
    ca=[c for c in a.columns if c.startswith(oldg+'_')]
    if not ca or new not in b.columns: res.append((new,oldg,None,None,None));continue
    x=a.loc[common,ca[0]].astype(float).values;y=b.loc[common,new].astype(float).values
    ok=~(np.isnan(x)|np.isnan(y))
    res.append((new,oldg,np.abs(x[ok]-y[ok]).max(),np.corrcoef(x[ok],y[ok])[0,1],(x[ok]==y[ok]).mean()))
r=pd.DataFrame(res,columns=['osd157','osd152','maxabs','pearson','frac_equal']);print(r.to_string())
print("exactly equal (maxabs==0):",(r.maxabs==0).sum(),"; pearson>0.999:",(r.pearson>0.999).sum(),"of",len(r))
# cross-matrix: is best match for each 157 sample the mapped 152 sample?
cols152=[c for c in a.columns if c.startswith('GSM')]
X=a.loc[common,cols152].astype(float);Y=b.loc[common,list(m)].astype(float)
C=np.corrcoef(np.nan_to_num(X.values).T,np.nan_to_num(Y.values).T)[:len(cols152),len(cols152):]
best=[cols152[i].split('_')[0] for i in C.argmax(0)]
print("best-correlated 152 sample equals mapped id:",sum(bb==m[s] for bb,s in zip(best,m)),"of",len(m))
