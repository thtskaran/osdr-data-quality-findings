# Which animal is each OSD-665 (EDL) sample?  Cross-tissue animal-identity test on RR-23 VST tables (27 animals, 11 tissues).
import pandas as pd, numpy as np, re, sys, itertools
from scipy.optimize import linear_sum_assignment
tis={'LVR':(463,463),'LNG':(464,464),'SPL':(506,506),'ADR':(512,512),'KDN':(513,513),'TMS':(515,515),'Cb':(525,525),'TA':(576,570),'EDL':(665,604),'Quad':(666,605),'SLS':(770,673)}
animals=[f'F{i}' for i in range(1,10)]+[f'G{i}' for i in range(1,10)]+[f'V{i}' for i in range(1,10)]
grp=np.array([a[0] for a in animals])
def load(osd,gl):
    d=pd.read_csv(f'data/OSD-{osd}/GLDS-{gl}_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
    ren={}
    for c in d.columns:
        m=re.search(r'_(FLT_F\d|GC_G\d|VIV_V\d)',c)
        ren[c]=m.group(1).split('_')[1]
    d=d.rename(columns=ren)
    d=d.loc[:,~d.columns.duplicated()]
    return d
M={}
for t,(o,g) in tis.items():
    d=load(o,g); M[t]=d; print(t,d.shape,[a for a in animals if a not in d.columns])
def resid(d,demean=True):
    d=d[[a for a in animals if a in d.columns]]
    d=d[d.mean(axis=1)>np.log2(10)]   # expressed genes (VST scale ~ log2)
    X=d.values.astype(float)
    if demean:
        for gname in 'FGV':
            idx=[i for i,a in enumerate(d.columns) if a[0]==gname]
            X[:,idx]-=X[:,idx].mean(axis=1,keepdims=True)
    sd=X.std(axis=1,keepdims=True); sd[sd==0]=1
    return pd.DataFrame(X/sd,index=d.index,columns=d.columns)
for demean in (True,False):
    Z={t:resid(M[t],demean) for t in M}
    def S(a,b):
        common=Z[a].index.intersection(Z[b].index)
        A=Z[a].loc[common]; B=Z[b].loc[common]
        cols_a=list(A.columns); cols_b=list(B.columns)
        return pd.DataFrame(A.values.T@B.values/len(common),index=cols_a,columns=cols_b)
    print('\n=== demean within group:',demean)
    # positive control: all pairs not involving EDL; accuracy of diagonal argmax, and mean diag minus mean off-diag
    res=[]
    for a,b in itertools.permutations(Z,2):
        s=S(a,b); common=[x for x in s.index if x in s.columns]
        s=s.loc[common,common]
        diag=np.diag(s.values).mean(); off=(s.values.sum()-np.trace(s.values))/(s.size-len(common))
        acc=np.mean([s.index[i]==s.columns[np.argmax(s.values[i])] for i in range(len(common))])
        res.append(dict(a=a,b=b,diag=diag,off=off,acc=acc,n=len(common)))
    r=pd.DataFrame(res); r['edl']=(r.a=='EDL')|(r.b=='EDL')
    print(r.groupby('edl')[['diag','off','acc']].mean())
    r.to_csv(f'{sys.argv[1]}/a3_pairwise_demean{int(demean)}.csv',index=False)
    print(r[r.edl].groupby(['a','b'])[['diag','off','acc']].mean().round(3).to_string())
    # consensus matrix EDL x each other tissue, averaged
    mats=[]
    for t in M:
        if t=='EDL': continue
        s=S('EDL',t); s=s.reindex(index=animals,columns=animals); mats.append(s.values)
    Sm=np.nanmean(np.stack(mats),axis=0)
    C=pd.DataFrame(Sm,index=animals,columns=animals)
    C.to_csv(f'{sys.argv[1]}/a3_EDL_consensus_matrix_demean{int(demean)}.csv')
    am=[animals[j] for j in np.nanargmax(Sm,axis=1)]
    ri,ci=linear_sum_assignment(-np.nan_to_num(Sm))
    print('EDL sample -> best match animal (argmax), Hungarian assignment')
    for i,a in enumerate(animals): print(a,am[i],animals[ci[i]])
    print('argmax accuracy',np.mean([a==b for a,b in zip(animals,am)]),'Hungarian',np.mean([animals[ci[i]]==animals[i] for i in range(27)]))
    # lag scan: mean over animals of C[i,i+k]
    for k in range(-4,5):
        v=[Sm[i,i+k] for i in range(27) if 0<=i+k<27]
        print('lag',k,'mean S',round(float(np.mean(v)),4))
