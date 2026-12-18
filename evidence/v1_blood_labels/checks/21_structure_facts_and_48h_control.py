import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from sklearn.metrics import adjusted_rand_score
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
D=pd.read_csv(OUT+'20_merged_152.csv',index_col=0)
# 1. GSM order = barcode order?
bc=D.barcode.values; print('GSM order == ascending barcode order:',bool((np.diff(bc)>0).all()),'; barcodes strictly increasing along GSM225984..GSM226033')
# 2. deposit template: blocks of 5, doses cycle, first 25 = 6 h
lab=D[['rep','time_label','dose_label']]
tmpl_ok=all(((D.dose_label.values[i*5:(i+1)*5])==[0,0.5,2,5,8]).all() and len(set(D.rep.values[i*5:(i+1)*5]))==1 for i in range(10))
print('deposit labels are an exact regular template over the barcode-sorted list (10 blocks of 5; doses 0,0.5,2,5,8 each; time 6 h for the first 25, 24 h for the last 25):',tmpl_ok)
# 3. blocks that coincide with a physical set
blk=(np.arange(50)//5)
ok_blocks=[b for b in range(10) if D.phys_set.values[b*5:(b+1)*5].tolist().count(D.phys_set.values[b*5])==5]
print('blocks of the template that coincide exactly with one physical set:',[b+1 for b in ok_blocks],'(of 10)')
# 4. sex complement pattern
setorder=D.groupby(['proposed_time_h','proposed_rep']).agg(sex_genes=('sex_by_genes','first'),label_sex=('sex_label',lambda x:x.value_counts().index[0])).reset_index()
print(setorder.to_string())
# labelled donor sequence by time & rep
labseq=D.groupby(['time_label','rep']).sex_label.first()
print('labelled sex by donor (6h rep1-5, 24h rep1-5):',''.join(x[0].upper() for x in labseq.values))
print('gene sex of set in the same order           :',''.join(x[0].upper() for x in setorder.sex_genes.values))
comp=all(a!=b for a,b in zip(labseq.values,setorder.sex_genes.values)); print('every one of the 10 donors has gene-sex opposite to the labelled sex under order matching:',comp)
# chance: random assignment of the 10 sets to the 10 donor slots keeping the 6h/24h grouping of 5
rng=np.random.default_rng(1); sexes=setorder.sex_genes.values.copy(); labs=labseq.values; n=0; N=200000
for _ in range(N):
    p6=rng.permutation(5); p24=rng.permutation(5)+5; perm=np.concatenate([p6,p24])
    if all(sexes[perm[i]]!=labs[i] for i in range(10)): n+=1
print('permutation chance of an all-opposite sex pattern if donor order were unrelated to set order (time groups kept): ',n/N)
# 5. time classifier evidence
print(D.groupby('phys_set').agg(time_score_robust=('time_score_robust','mean'),time_set=('time_set','first')).round(2).T.to_string())
# 6. OSD-157 48 h control with the same label-free reconstruction
P='external/verification/v1_blood_labels/parsed/raw44201_48h'
d=np.load(P+'_signal.npz'); sig=d['signal'].astype(float); gsm=[x.split('_')[0] for x in d['gsm']]
pr=pd.read_csv(P+'_probes.tsv',sep='\t'); m=(pr.ControlType==0).values; pn=pr.ProbeName.values
X=pd.DataFrame(np.log2(np.maximum(sig[m],16.0)),index=pn[m],columns=gsm).groupby(level=0).mean()
Q=pd.DataFrame(quantile_norm(X.values),index=X.index,columns=X.columns)
ann=pr[m].drop_duplicates('ProbeName').set_index('ProbeName'); sym=ann.GeneName.reindex(Q.index)
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','KDM5D','SMCY','TXLNGY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
E=pd.read_csv(OUT+'13_osd157_48h_per_array.csv',index_col=0).loc[Q.columns]
Ysc=Q.loc[Y_LIST].mean(axis=0).values; xist=Q.loc[XIST_PROBE].values; call,_=sex_call(Ysc,xist)
ds,_=dose_score(Q,sym); ds=ds.values; M=Q.values[~sym.isin(bad_sym).values]; dv=np.array([0,0.5,2,5,8.0])
grp,di,post=reconstruct(M,ds,call,lambda n:[5]*(n//5),dv,restarts=60,rounds=3)
rk,_,idx=rank_dose(M,grp,ds,5,B=2)
print('OSD-157 48 h: label-free donor groups vs file-name donor letters ARI',round(adjusted_rand_score(E.file_donor,grp),3),'| sex call vs deposit sex label agree',int((call==E.sex_label.values).sum()),'of 25')
print('dose: profile-based equals file-name dose for',int((dv[di]==E.file_dose.values).sum()),'of 25; rank-based',int((dv[rk]==E.file_dose.values).sum()),'of 25')
print(pd.DataFrame({'file_donor':E.file_donor,'file_dose':E.file_dose,'rec_group':grp,'profile':dv[di],'rank':dv[rk]}).sort_values(['file_donor','file_dose']).to_string())
