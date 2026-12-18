# Is the 6 h / 24 h call for the two ambiguous physical sets (P5 = 04-04-2007 female set, P9 = 02-28/03-01-2007 male set) robust to the scan-date batch?
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy import stats
from scipy.cluster.hierarchy import linkage
from vlib import *
OUT='research_notes/NASA record verification/v1_blood_labels/checks/'
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
T=pd.read_csv(OUT+'11_reconstruct_152.csv',index_col=0); Q=Q[T.index]
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','SMCY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
keep=~sym.isin(bad_sym).values
M=Q.values[keep]; names=Q.index[keep]
ps=T.phys_set.values
sets=['P1','P2','P3','P4','P5','P6','P7','P8','P9','P10']
# dose-residualise within set (centre per set removes donor/time/batch; here we want the opposite: keep set means, remove dose)
Rd=residualise_on(M,T.dose_inferred.values.astype(float) if False else T.dose_score.values)
cent=np.stack([Rd[:,ps==s].mean(1) for s in sets],1)   # probes x sets
top=np.argsort(cent.var(1))[-3000:]
Cc=np.corrcoef(cent[top].T); D=1-Cc
print('set-centroid correlation (dose-residualised, 3000 most variable probes):')
print(pd.DataFrame(Cc,index=sets,columns=sets).round(2).to_string())
Z=linkage(cent[top].T,'average',metric='correlation')
print('average-linkage merge order (set indices into',sets,'):'); print(Z[:,:3].round(3))
# training definition
t6=['P1','P2','P3','P4']; t24=['P6','P7','P8','P10']
y6=np.isin(ps,t6); y24=np.isin(ps,t24)
a6=M[:,y6]; a24=M[:,y24]
tt=stats.ttest_ind(a24,a6,axis=1,equal_var=False).statistic
# batch within 6 h group: Dec-2006 sets (P3,P4) vs Jan-2007 sets (P1,P2)
dec=np.isin(ps,['P3','P4']); jan=np.isin(ps,['P1','P2'])
tb=stats.ttest_ind(M[:,jan],M[:,dec],axis=1,equal_var=False).statistic
print('time-gene candidates (|t_time|>6):',(np.abs(tt)>6).sum(),'; of these with |t_batch(Jan vs Dec)|<2:',((np.abs(tt)>6)&(np.abs(tb)<2)).sum())
def score(sel,label):
    w=np.sign(tt[sel])*1.0
    mu6=M[sel][:,y6].mean(1); mu24=M[sel][:,y24].mean(1); mid=(mu6+mu24)/2; d=(mu24-mu6)
    sc=((M[sel]-mid[:,None])*d[:,None]/np.maximum(np.abs(d)[:,None],0.2)**2).mean(0)   # +1 ~ 24h centroid, -1 ~ 6h centroid
    S=pd.Series(sc,index=T.index)
    r=S.groupby(ps).mean().reindex(sets)
    print(label,'| n genes',sel.sum()); print('  set mean score (-1=6h centroid, +1=24h centroid):',r.round(2).to_dict())
    return S
S_all=score(np.abs(tt)>6,'all time genes')
S_rob=score((np.abs(tt)>6)&(np.abs(tb)<2),'batch-robust time genes (no Dec/Jan difference)')
# even stricter: genes whose Dec-vs-Jan difference is far smaller than the time difference
sel=(np.abs(tt)>6)&(np.abs(tb)<1)
S_rob2=score(sel,'strict batch-robust')
# leave-one-set-out accuracy using batch-robust genes (training sets only)
res=[]
for s in t6+t24:
    trn=np.isin(ps,[x for x in t6+t24 if x!=s]); te=ps==s
    yy=np.isin(ps,t24)
    mu1=M[:,trn&yy].mean(1); mu0=M[:,trn&~yy].mean(1); v=(M[:,trn&yy].var(1)+M[:,trn&~yy].var(1))/2+1e-3
    tstat=np.abs(mu1-mu0)/np.sqrt(v)
    tb2=stats.ttest_ind(M[:,jan&trn],M[:,dec&trn],axis=1,equal_var=False).statistic if s not in ['P1','P2','P3','P4'] else tb
    cand=np.where((tstat>np.sort(tstat)[-300])&(np.abs(tb2)<2))[0]
    w=(mu1-mu0)[cand]/v[cand]; b=((mu1+mu0)/2)[cand]
    sc=((M[cand][:,te]-b[:,None])*w[:,None]).sum(0)
    res.append((s,len(cand),float((sc>0).mean()),'24' if s in t24 else '6'))
print('LOSO with batch-robust genes (fraction of arrays called 24h):',res)
# OSD-155 external 6 h reference (NASA normalised table; sham arrays only)
T155=pd.read_csv('data/OSD-155/GLDS-155_array_normalized_expression_GLmicroarray.csv',low_memory=False)
cols=[c for c in T155.columns if c.endswith('extract 1')]
import csv
rows=list(csv.reader(open('data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt'),delimiter='\t')); h=rows[0]
dose155={r[1]:float(r[h.index('Factor Value[Absorbed Radiation Dose]')]) for r in rows[1:]}
ctrl=[c for c in cols if dose155[c]==0]
X155=T155.set_index('ProbeName')[ctrl]; X155=X155[~X155.index.duplicated()]
common=[p for p in names if p in X155.index]
idx=np.array([i for i,p in enumerate(names) if p in X155.index]); 
ref=X155.loc[names[idx]].astype(float).mean(1).values
# compare: for time-genes, express 6h-ref (OSD-155 controls), P1-4 controls, 24h controls on common probes: distance to each
ctl=(T.dose_inferred.values==0)
def cm(mask): return M[:,mask&ctl].mean(1)
mu_6=cm(y6); mu_24=cm(y24)
for lab,sel in [('time genes |t|>6',np.abs(tt)>6),('batch-robust',(np.abs(tt)>6)&(np.abs(tb)<2))]:
    ii=np.where(sel[idx])[0]
    base6=mu_6[idx][ii]; base24=mu_24[idx][ii]; r155=ref[ii]
    # per-array position on the 6->24 axis using only control arrays of each set
    d=base24-base6
    pos={}
    for s in sets:
        a=cm(ps==s)[idx][ii]
        pos[s]=float(((a-base6)*d).sum()/(d*d).sum())
    pos['OSD155_6h_ctrl']=float(((r155-base6-(r155-base6).mean()+0)*d).sum()/(d*d).sum())  # mean-shifted to remove absolute offset
    print(lab,'projection of control profile onto 6h->24h axis (0=6h centroid, 1=24h centroid):',{k:round(v,2) for k,v in pos.items()})
T['time_score_robust']=S_rob2.round(3)
T.to_csv(OUT+'12_time_robust_152.csv')
