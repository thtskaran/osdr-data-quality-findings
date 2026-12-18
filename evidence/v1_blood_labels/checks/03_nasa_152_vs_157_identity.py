# Is every OSD-152 array the same array as one OSD-157 (G4112A) array? Compare whole normalised columns.
import pandas as pd, numpy as np
a=pd.read_csv('data/OSD-152/GLDS-152_array_normalized_expression_GLmicroarray.csv',low_memory=False)
b=pd.read_csv('data/OSD-157/GLDS-157_array_normalized_expression_G4112A_GLmicroarray.csv',low_memory=False)
print('probe order identical?', (a.ProbeName.values==b.ProbeName.values).all(), 'same set', set(a.ProbeName)==set(b.ProbeName))
b=b.set_index('ProbeName'); a=a.set_index('ProbeName')
ua=a.index[~a.index.duplicated(keep=False)]; ub=b.index[~b.index.duplicated(keep=False)]
com=ua.intersection(ub); print('unique common probes',len(com))
a=a.loc[com]; b=b.loc[com]
sa=[c for c in a.columns if c.startswith('GSM')]; sb=[c for c in b.columns if c.startswith('GSM') ]
A=a[sa].values.astype(float); B=b[sb].values.astype(float)
sg=pd.read_csv('data/OSD-152/GLDS-152_array_SampleTable_GLmicroarray.csv').set_index('sample')['group']
sb_tab=pd.read_csv('data/OSD-157/GLDS-157_array_SampleTable_G4112A_GLmicroarray.csv').set_index('sample')['group']
rows=[]
for i,s in enumerate(sa):
    d=1-np.array([np.corrcoef(A[:,i],B[:,k])[0,1] for k in range(B.shape[1])])
    j=int(np.argmin(d))
    rows.append((s.replace('_Cyanine-3_sample',''),sg[s],sb[j],sb_tab[sb[j]],d[j],np.sort(d)[1]))
r=pd.DataFrame(rows,columns=['gsm152','label152','gsm157','label157','1-r_best','1-r_second'])
pd.set_option('display.width',250,'display.max_colwidth',80)
print(r.to_string())
print('n exact matches (1-r<1e-3):',(r['1-r_best']<1e-3).sum(),'of',len(r))
print('unique 157 targets',r.gsm157.nunique())
r['dose_time_label_agree']=[x.split('& ',1)[1]==y.split('& ',1)[1] if True else None for x,y in zip(r.label152,r.label157)]
r.to_csv('research_notes/NASA record verification/v1_blood_labels/checks/03_152_vs_157_array_identity.csv',index=False)
