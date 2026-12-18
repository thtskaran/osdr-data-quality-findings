import pandas as pd, numpy as np, glob
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict
d=pd.read_csv('data/OSD-771/OSD-771_metadata_OSD-771-ISA/s_OSD-771.txt',sep='\t',dtype=str)
d['code']=d['Sample Name'].str.extract(r'_(YNG|OLD)_')[0]; d['agef']=d['Factor Value[Age]']
d['flag']=((d.code=='YNG')&(d.agef!='12'))|((d.code=='OLD')&(d.agef!='29'))
print('flagged',d.flag.sum(),'of',len(d))
f=glob.glob('data/OSD-771/*VST_Counts_GLbulkRNAseq.csv')[0]
X=pd.read_csv(f,index_col=0)
d=d.set_index('Sample Name').loc[X.columns]
Xt=X.T; Xt=Xt.loc[:,Xt.var()>Xt.var().quantile(0.5)]
Xz=(Xt-Xt.mean())/Xt.std()
y=(d.code=='OLD').values.astype(int)
ok=~d.flag.values
clf=LogisticRegression(C=0.01,max_iter=2000)
# cross-validated accuracy on unflagged
pred=cross_val_predict(clf,Xz.values[ok],y[ok],cv=5); print('CV accuracy of code from expression on 64 unflagged samples:',(pred==y[ok]).mean())
clf.fit(Xz.values[ok],y[ok]); p=clf.predict_proba(Xz.values[~ok])[:,1]
res=pd.DataFrame({'sample':d.index[~ok],'name_code':d.code.values[~ok],'age_factor':d.agef.values[~ok],'p_old_from_expression':p.round(3)})
res['expression_says']=np.where(res.p_old_from_expression>0.5,'OLD','YNG')
res['agrees_with_name']=res.expression_says==res.name_code
res['agrees_with_factor']=res.expression_says==np.where(res.age_factor=='29','OLD','YNG')
print(res.to_string()); print('agree name',res.agrees_with_name.sum(),'agree factor',res.agrees_with_factor.sum())
res.to_csv('research_notes/NASA record verification/v6_identifiers/checks/d1_osd771_flagged_samples.csv',index=False)
# contrast group composition
st=pd.read_csv('data/OSD-771/GLDS-674_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
st['code']=[s.split('_')[-2] for s in st.index]
print(pd.crosstab(st.condition,st.code).to_string())
