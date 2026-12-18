# Validation of the label-free reconstruction on OSD-155 (labels believed right) and scramble/audit tests.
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
meta=pd.DataFrame([{'sample':r[1],'donor':g(r,'Characteristics[Donor]'),'sex':g(r,'Characteristics[Sex]').lower(),'dose':float(g(r,'Factor Value[Absorbed Radiation Dose]'))} for r in rows[1:]]).set_index('sample').loc[samp]
X=T.set_index('ProbeName'); symb=X.SYMBOL; X=X[samp].astype(float); dup=X.index.duplicated(); X=X[~dup]; symb=symb[~dup]; X=X.dropna(); symb=symb.reindex(X.index)
Ysc=X.loc[Y_LIST].mean(axis=0).values; xist=X.loc[XIST_PROBE].values
call,(ty,gy,tx,gx)=sex_call(Ysc,xist)
meta['sex_by_genes']=call
print('OSD-155 sex: label vs genes'); print(pd.crosstab(meta.sex,meta.sex_by_genes)); print('gaps: Y score',round(gy,2),'XIST',round(gx,2))
ds,_=dose_score(X,symb); ds=ds.values
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
M=X.values[~symb.isin(bad_sym).values]
dv=[0.0,0.1,0.5,2.0]
def sizes_fn(n):
    k=int(np.ceil(n/4)); return [4]*(k-1)+[n-4*(k-1)]
grp,di,post=reconstruct(M,ds,call,sizes_fn,dv,restarts=40,rounds=3)
meta['rec_donor']=grp; meta['dose_inf']=np.array(dv)[di]
ari=adjusted_rand_score(meta.donor,meta.rec_donor); ct=pd.crosstab(meta.rec_donor,meta.donor); purity=ct.max(axis=1).sum()/ct.values.sum()
print('RECONSTRUCTION (label-free): donor ARI',round(ari,4),'purity',round(purity,3),'| dose accuracy',round((meta.dose_inf==meta.dose).mean(),3))
print(pd.crosstab(meta.dose,meta.dose_inf))
# map reconstructed donors -> majority labelled donor, then compute array-level correctness of full (donor,dose) recovery
maj=ct.idxmax(axis=1); meta['rec_donor_label']=meta.rec_donor.map(maj)
meta['full_ok']=(meta.rec_donor_label==meta.donor)&(meta.dose_inf==meta.dose)
print('arrays whose (donor,dose) both recovered:',int(meta.full_ok.sum()),'of',len(meta))
# ---- scrambles: label audit = compare scrambled labels with reconstruction (label-free)
rng=np.random.default_rng(5)
donors=meta.donor.values; doses=meta.dose.values; sx=meta.sex.values
def audit(lab_donor,lab_dose,lab_sex,truth_changed,name):
    # array flagged if: sex label != gene call, or dose label != inferred dose, or labelled donor group not consistent with reconstructed grouping
    ct2=pd.crosstab(lab_donor,meta.rec_donor.values); lab2rec=ct2.idxmax(axis=1)
    inconsistent_donor=np.array([lab2rec[d]!=r for d,r in zip(lab_donor,meta.rec_donor.values)])
    flag_sex=lab_sex!=meta.sex_by_genes.values
    flag_dose=lab_dose!=meta.dose_inf.values
    flag=flag_sex|flag_dose|inconsistent_donor
    tp=(flag&truth_changed).sum(); fn=(~flag&truth_changed).sum(); fp=(flag&~truth_changed).sum(); tn=(~flag&~truth_changed).sum()
    print(f'{name:55s} changed {truth_changed.sum():3d} | detected {tp:3d} | missed {fn:3d} | false alarms {fp:3d} of {int((~truth_changed).sum())} unchanged')
    return flag
base=np.zeros(len(meta),bool)
audit(donors,doses,sx,base,'0 none (labels as deposited, control)')
# S1 inverted sex for all
inv=np.where(sx=='male','female','male'); audit(donors,doses,inv,np.ones(len(meta),bool),'S1 all sex labels inverted')
# S2 positional relabelling: sort arrays by an arbitrary order and re-cut blocks of 4 -> labels shift
order=np.arange(len(meta)); lab_d=np.empty(len(meta),object); lab_dose=np.empty(len(meta)); 
ud=list(dict.fromkeys(donors))
for pos,i in enumerate(order):
    lab_d[i]=ud[(pos//4)%len(ud)]; lab_dose[i]=dv[pos%4]
ch=(lab_d!=donors)|(lab_dose!=doses); audit(lab_d,lab_dose,sx,ch,'S2 positional labels from arbitrary file order')
# S3 within-donor dose permutation in 25% of donors (random cyclic shift)
lab_dose=doses.copy(); chosen=rng.choice(ud,6,replace=False)
for d in chosen:
    ix=np.where(donors==d)[0]; k=rng.integers(1,len(ix)); lab_dose[ix]=np.roll(doses[ix],k)
ch=lab_dose!=doses; audit(donors,lab_dose,sx,ch,'S3 cyclic dose shift within 6 of 24 donors')
# S4 random pairwise swaps of dose labels within donor for 20 arrays
lab_dose=doses.copy(); 
for _ in range(10):
    d=rng.choice(ud); ix=np.where(donors==d)[0]; a,b=rng.choice(ix,2,replace=False); lab_dose[[a,b]]=lab_dose[[b,a]]
ch=lab_dose!=doses; audit(donors,lab_dose,sx,ch,'S4 ten random within-donor dose swaps')
# S5 20 arrays given another donor's labels (donor swap) 
lab_d=donors.copy(); lab_dose=doses.copy(); idx=rng.choice(len(meta),20,replace=False); sh=np.roll(idx,1)
lab_d[idx]=donors[sh]; lab_dose[idx]=doses[sh]; lab_sx=sx.copy(); lab_sx[idx]=sx[sh]
ch=(lab_d!=donors)|(lab_dose!=doses)|(lab_sx!=sx); audit(lab_d,lab_dose,lab_sx,ch,'S5 20 arrays carry another array\'s donor+dose+sex labels')
meta.to_csv(OUT+'16_osd155_pipeline_per_array.csv')
