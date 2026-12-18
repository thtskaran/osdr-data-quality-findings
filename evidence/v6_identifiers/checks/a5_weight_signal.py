# Does expression carry a body-weight signal? Derive a weight signature from tissues other than EDL (using the 10-study consensus weights),
# apply to EDL rows, compare correlation using consensus weights vs the weights printed in OSD-665.
import pandas as pd, numpy as np, re
from scipy.stats import spearmanr, pearsonr
tis={'LVR':(463,463),'LNG':(464,464),'SPL':(506,506),'ADR':(512,512),'KDN':(513,513),'TMS':(515,515),'Cb':(525,525),'TA':(576,570),'EDL':(665,604),'Quad':(666,605),'SLS':(770,673)}
animals=[f'F{i}' for i in range(1,10)]+[f'G{i}' for i in range(1,10)]+[f'V{i}' for i in range(1,10)]
cons=pd.read_csv('research_notes/NASA record verification/v6_identifiers/checks/a2_consensus_rr23.csv',index_col=0)
w_cons=np.array([float(x) for x in cons.wt]); 
rw=pd.read_csv('research_notes/NASA record verification/v6_identifiers/checks/a2_osd665_rowwise.csv'); rw=rw[~rw['sample'].str.contains('techrep2')]
w_665=rw.wt665.astype(float).values   # per row in file order (F1..V9 order)
print('consensus weights vs 665 weights: corr',np.corrcoef(w_cons,w_665)[0,1])
def load(osd,gl):
    d=pd.read_csv(f'data/OSD-{osd}/GLDS-{gl}_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
    d.columns=[re.search(r'_(FLT_F\d|GC_G\d|VIV_V\d)',c).group(1).split('_')[1] for c in d.columns]
    return d.loc[:,~d.columns.duplicated()].reindex(columns=animals)
def dm(d):
    X=d.values.astype(float)
    for g in 'FGV':
        idx=[i for i,a in enumerate(animals) if a[0]==g]; X[:,idx]-=np.nanmean(X[:,idx],axis=1,keepdims=True)
    return X
wd=w_cons.copy()
for g in range(3): wd[9*g:9*g+9]-=wd[9*g:9*g+9].mean()
w665d=w_665.copy()
for g in range(3): w665d[9*g:9*g+9]-=w665d[9*g:9*g+9].mean()
out=[]
E=load(665,604); Eg=E[E.mean(axis=1)>np.log2(10)]; XE=dm(Eg); 
for src in ['TA','Quad','SLS','LVR','KDN','ADR','LNG','TMS','Cb','SPL']:
    D=load(*tis[src]); D=D[(D.mean(axis=1)>np.log2(10))&(D.notna().sum(axis=1)>=22)]
    X=dm(D)
    ok=~np.isnan(X).any(axis=0)
    # gene-wise correlation with consensus within-group-demeaned weight
    Xz=(X[:,ok]-X[:,ok].mean(1,keepdims=True)); Xz/=Xz.std(1,keepdims=True)+1e-9
    wz=(wd[ok]-wd[ok].mean())/wd[ok].std()
    r=Xz@wz/ok.sum()
    sig=pd.Series(r,index=D.index)
    common=sig.index.intersection(Eg.index)
    s=sig.loc[common].values
    # EDL score
    XEc=pd.DataFrame(XE,index=Eg.index,columns=animals).loc[common].values
    XEz=XEc/ (XEc.std(1,keepdims=True)+1e-9)
    score=(s[:,None]*XEz).sum(0)
    r_cons=pearsonr(score,wd)[0]; r_665=pearsonr(score,w665d)[0]
    # null: random within-group permutations of EDL weights
    rng=np.random.default_rng(0)
    null=[]
    for _ in range(5000):
        p=np.arange(27)
        for g in range(3): p[9*g:9*g+9]=rng.permutation(np.arange(9*g,9*g+9))
        null.append(pearsonr(score,wd[p])[0])
    out.append((src,r_cons,r_665,np.mean(np.array(null)>=r_cons)))
    print(f'signature from {src:5s}: r(EDL score, consensus weight)={r_cons:+.3f} (perm p={np.mean(np.array(null)>=r_cons):.4f})  r(EDL score, 665-listed weight)={r_665:+.3f}')
