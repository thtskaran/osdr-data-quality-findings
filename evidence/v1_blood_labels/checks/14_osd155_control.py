# Positive/negative control on OSD-155 (same lab, 24 donors x 4 doses, 6 h). Input: NASA normalised table (raw re-run follows when raw files are complete).
import sys, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from sklearn.metrics import adjusted_rand_score
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
T=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
samp=[c for c in T.columns if c.endswith('extract 1')]
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=rows[0]
g=lambda r,k:r[h.index(k)]
meta=pd.DataFrame([{'sample':r[1],'donor':g(r,'Characteristics[Donor]'),'sex':g(r,'Characteristics[Sex]'),'dose':float(g(r,'Factor Value[Absorbed Radiation Dose]')),'smoker':g(r,'Factor Value[Smoking Status]')} for r in rows[1:]]).set_index('sample').loc[samp]
X=T.set_index('ProbeName'); symb=X.SYMBOL; X=X[samp].astype(float)
dup=X.index.duplicated(); X=X[~dup]; symb=symb[~dup]
# probes with all values
X=X.dropna(); symb=symb.reindex(X.index)
# a) sex genes
Y=[p for p in Y_LIST if p in X.index]; Ysc=X.loc[Y].mean(axis=0); xist=X.loc[XIST_PROBE]
call=np.where((Ysc>Ysc.median())&(xist<xist.median()),'Male',np.where((Ysc<Ysc.median())&(xist>xist.median()),'Female','AMBIG'))
meta['sex_by_genes']=call
print('OSD-155 sex label vs gene call:\n',pd.crosstab(meta.sex,meta.sex_by_genes))
print('Y-score gap (male min - female max):',round(Ysc[meta.sex=='Male'].min()-Ysc[meta.sex=='Female'].max(),2),' XIST gap (female min - male max):',round(xist[meta.sex=='Female'].min()-xist[meta.sex=='Male'].max(),2))
# b) dose score per donor
ds,n=dose_score(X,symb); meta['dose_score']=ds; print('dose probes',n)
ok=0; bad=[]
for d,gg in meta.groupby('donor'):
    gg=gg.sort_values('dose'); rho=gg.dose_score.corr(gg.dose,method='spearman')
    mono=(np.diff(gg.dose_score.values)>0).all()
    ok+=mono
    if not mono: bad.append((d,list(gg.dose.values),list(gg.dose_score.round(2).values)))
print('donors with strictly increasing dose score across all labelled doses:',ok,'of',meta.donor.nunique())
print('donors not strictly monotone (mostly 0 vs 0.1 Gy or 0.5 vs 0.1):',len(bad)); 
for b in bad: print('  ',b)
# monotone ignoring the 0 vs 0.1 pair
ok2=0
for d,gg in meta.groupby('donor'):
    gg=gg[gg.dose!=0.1].sort_values('dose'); ok2+=(np.diff(gg.dose_score.values)>0).all()
print('donors monotone for doses 0, 0.5, 2 only:',ok2)
print('mean score by dose:',meta.groupby('dose').dose_score.mean().round(3).to_dict())
# c) reconstruction without labels
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
keep=~symb.isin(bad_sym).values; M=X.values[keep]
grp=np.full(len(meta),-1); gid=0
for sx in ['Female','Male']:
    ix=np.where(meta.sex_by_genes.values==sx)[0]; nn=len(ix); k=int(np.ceil(nn/4)); sizes=[4]*(k-1)+[nn-4*(k-1)]
    R=residualise_on(M[:,ix],ds.values[ix]); top=np.argsort(R.var(1))[-3000:]; C=np.corrcoef(R[top].T)
    gp,s,frac=balanced_partition_sizes(C,sizes,restarts=40,seed=2)
    print(sx,'arrays',nn,'groups',k,'sizes',sizes,'best objective',round(s,2),'restarts reaching best',round(frac,2))
    grp[ix]=gp+gid; gid+=k
meta['rec_donor']=grp
ari=adjusted_rand_score(meta.donor,meta.rec_donor); print('ARI donor reconstruction vs labelled donors:',round(ari,4))
ct=pd.crosstab(meta.rec_donor,meta.donor); purity=(ct.max(1).sum()/ct.values.sum()); print('purity',round(purity,3))
# d) dose assignment per reconstructed donor
dv=np.array([0,0.1,0.5,2.0])
assign,post=assign_doses2(M,meta.rec_donor.values,dv,init_score=ds.values)
meta['dose_inferred']=dv[assign]; meta['dose_post']=post.max(1)
acc=(meta.dose_inferred==meta.dose).mean(); print('dose assignment accuracy vs labels (all 4 doses):',round(acc,3),' per dose:',meta.assign(ok=meta.dose_inferred==meta.dose).groupby('dose').ok.mean().round(3).to_dict())
conf=pd.crosstab(meta.dose,meta.dose_inferred); print(conf)
# using labelled donors (oracle grouping) for reference
assign2,post2=assign_doses2(M,meta.donor.factorize()[0],dv,init_score=ds.values)
print('with true donor groups, dose accuracy:',round((dv[assign2]==meta.dose.values).mean(),3))
meta.to_csv(OUT+'14_osd155_control_per_array.csv')
