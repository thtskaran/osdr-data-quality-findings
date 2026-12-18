"""Shared helpers for the v1 blood-label checks (own code; marker lists chosen a priori or from OSD-155 labelled controls)."""
import numpy as np, pandas as pd
from scipy.stats import rankdata, spearmanr

# Y-linked probes with AUC=1.0 for labelled sex in OSD-155 (script 07; NASA table, 95 arrays), plus XIST. Probe IDs are Agilent G4112A/F ProbeName.
Y_PROBES = {'RPS4Y1':['A_23_P259314'],'DDX3Y':['A_24_P130936'],'ZFY':['A_24_P942743'],'TXLNGY':['A_23_P364792'],
            'EIF1AY':['A_23_P148629','A_24_P237511'],'RPS4Y2':['A_23_P324384']}
Y_LIST = [p for v in Y_PROBES.values() for p in v]
XIST_PROBE = 'A_24_P500584'

# Established dose-responsive (p53-pathway / ionising-radiation-induced in blood) genes, chosen a priori from the biodosimetry literature
# (Amundson 2001-2008; Paul & Amundson 2008 Table 1; Kabacik 2011; Dressman 2007). All are up-regulated by radiation in blood.
DOSE_UP = ['CDKN1A','DDB2','FDXR','GADD45A','BBC3','MDM2','PHPT1','SESN1','XPC','TNFRSF10B','ZMAT3','TRIAP1','PCNA','BAX','CCNG1','PPM1D','PLK3','EI24','POLH','TRIM22','RPS27L','GDF15','ASCC3']

def zscore_rows(M):
    mu=M.mean(1,keepdims=True); sd=M.std(1,keepdims=True); sd[sd==0]=1
    return (M-mu)/sd

def quantile_norm(M):
    """M: probes x arrays (finite). Quantile normalise columns to the mean sorted profile."""
    order=np.argsort(M,axis=0); ranks=np.empty_like(order)
    srt=np.sort(M,axis=0); ref=srt.mean(1)
    out=np.empty_like(M)
    for j in range(M.shape[1]):
        out[order[:,j],j]=ref
    return out

def dose_score(L, genes_by_probe, genes=DOSE_UP):
    """L: DataFrame probes x arrays (log2). genes_by_probe: Series probe->symbol. returns per-array mean z over probes of listed genes."""
    sel=genes_by_probe[genes_by_probe.isin(genes)].index.intersection(L.index)
    Z=zscore_rows(L.loc[sel].values.astype(float))
    return pd.Series(Z.mean(0),index=L.columns), len(sel)

# ---------------------------------------------------------------- reconstruction machinery
import itertools
def residualise_on(M, x, deg=2):
    D=np.column_stack([x**k for k in range(deg+1)]); beta=np.linalg.lstsq(D,M.T,rcond=None)[0]
    return M-(D@beta).T

def balanced_partition(C, k, m, restarts=300, seed=0):
    """Partition n=k*m items into k groups of exactly m maximising sum of within-group similarities C (n x n). Random restarts + swap local search."""
    rng=np.random.default_rng(seed); n=C.shape[0]; best=None; scores=[]
    for r in range(restarts):
        perm=rng.permutation(n); g=np.empty(n,int)
        for i,p in enumerate(perm): g[p]=i//m
        improved=True
        while improved:
            improved=False
            for a in range(n):
                for b in range(a+1,n):
                    if g[a]==g[b]: continue
                    ga,gb=g[a],g[b]
                    ma=np.where(g==ga)[0]; mb=np.where(g==gb)[0]
                    # gain of swapping a and b
                    old=C[a,ma].sum()-C[a,a]+C[b,mb].sum()-C[b,b]
                    new=C[a,mb].sum()-C[a,b]+C[b,ma].sum()-C[b,a]
                    if new>old+1e-12:
                        g[a],g[b]=gb,ga; improved=True
        s=sum(C[np.ix_(np.where(g==q)[0],np.where(g==q)[0])].sum()-np.trace(C[np.ix_(np.where(g==q)[0],np.where(g==q)[0])]) for q in range(k))/2
        scores.append(s)
        if best is None or s>best[0]+1e-9: best=(s,g.copy())
    scores=np.array(scores)
    return best[1], best[0], float((scores>=best[0]-1e-9).mean())

def canon(g):
    """relabel groups by first appearance"""
    m={}; out=[]
    for x in g:
        if x not in m: m[x]=len(m)
        out.append(m[x])
    return np.array(out)

def assign_doses(Cen, groups, doses, n_top=600, iters=15, init_score=None):
    """Cen: probes x arrays matrix; groups: array->set id. Within each set the arrays are a permutation of `doses`.
    Learns per-dose mean profiles on set-centred data; assigns by exhaustive permutation likelihood. Returns assigned dose index per array, posterior matrix (arrays x dose), history."""
    n=Cen.shape[1]; K=len(doses); sets=sorted(set(groups))
    G=np.asarray(groups)
    Z=Cen.copy()
    for s in sets:
        ix=np.where(G==s)[0]; Z[:,ix]-=Z[:,ix].mean(1,keepdims=True)
    assign=np.zeros(n,int)
    for s in sets:
        ix=np.where(G==s)[0]; r=rankdata(init_score[ix]); assign[ix]=(r-1).astype(int)
    perms=list(itertools.permutations(range(K)))
    for it in range(iters):
        # per-dose profile
        prof=np.stack([Z[:,assign==k].mean(1) for k in range(K)],1)
        # choose responsive probes: between-dose variance of profile
        sc=prof.var(1); top=np.argsort(sc)[-n_top:]
        P=prof[top]; new=assign.copy(); post=np.zeros((n,K))
        sse_all={}
        for s in sets:
            ix=np.where(G==s)[0]; X=Z[top][:,ix]
            # cost[i,k]
            cost=((X[:,:,None]-P[:,None,:])**2).sum(0)  # len(ix) x K
            sse=np.array([cost[np.arange(len(ix)),list(p)].sum() for p in perms])
            sigma2=max(sse.min()/ (X.shape[0]*len(ix)),1e-6)
            w=np.exp(-(sse-sse.min())/(2*sigma2)); w/=w.sum()
            bp=perms[int(np.argmin(sse))]
            new[ix]=np.array(bp)
            for pi,p in enumerate(perms):
                for a,k in enumerate(p): post[ix[a],k]+=w[pi]
        if (new==assign).all(): assign=new; break
        assign=new
    return assign, post

def balanced_partition_sizes(C, sizes, restarts=100, seed=0):
    """Like balanced_partition but groups may have different (given) sizes, e.g. [4]*11+[3]."""
    rng=np.random.default_rng(seed); n=C.shape[0]; assert sum(sizes)==n
    lab0=np.concatenate([[i]*s for i,s in enumerate(sizes)])
    best=None; scores=[]
    for r in range(restarts):
        g=rng.permutation(lab0)
        improved=True
        while improved:
            improved=False
            for a in range(n):
                for b in range(a+1,n):
                    if g[a]==g[b]: continue
                    ga,gb=g[a],g[b]
                    ma=np.where(g==ga)[0]; mb=np.where(g==gb)[0]
                    old=C[a,ma].sum()-C[a,a]+C[b,mb].sum()-C[b,b]
                    new=C[a,mb].sum()-C[a,b]+C[b,ma].sum()-C[b,a]
                    if new>old+1e-12:
                        g[a],g[b]=gb,ga; improved=True
        s=0
        for q in range(len(sizes)):
            ix=np.where(g==q)[0]; s+=(C[np.ix_(ix,ix)].sum()-np.trace(C[np.ix_(ix,ix)]))/2
        scores.append(s)
        if best is None or s>best[0]+1e-9: best=(s,g.copy())
    scores=np.array(scores)
    return best[1], best[0], float((scores>=best[0]-1e-9).mean())

def assign_doses2(Cen, groups, doses, n_top=600, iters=15, init_score=None, sigma_floor=None):
    """Generalised dose assignment: groups may hold fewer arrays than len(doses) (injective mapping)."""
    n=Cen.shape[1]; K=len(doses); G=np.asarray(groups); sets=sorted(set(G))
    Z=Cen.copy()
    for s in sets:
        ix=np.where(G==s)[0]; Z[:,ix]-=Z[:,ix].mean(1,keepdims=True)
    assign=np.zeros(n,int)
    for s in sets:
        ix=np.where(G==s)[0]; r=rankdata(init_score[ix]).astype(int)-1
        # spread ranks over available dose indices (rank r of m -> dose index nearest r*(K-1)/(m-1))
        m=len(ix)
        assign[ix]=np.round(r*(K-1)/max(m-1,1)).astype(int) if m<K else r
    post=np.zeros((n,K))
    for it in range(iters):
        prof=np.stack([Z[:,assign==k].mean(1) if (assign==k).any() else np.zeros(Z.shape[0]) for k in range(K)],1)
        sc=prof.var(1); top=np.argsort(sc)[-n_top:]; P=prof[top]
        new=assign.copy(); post=np.zeros((n,K))
        for s in sets:
            ix=np.where(G==s)[0]; X=Z[top][:,ix]; m=len(ix)
            perms=list(itertools.permutations(range(K),m))
            cost=((X[:,:,None]-P[:,None,:])**2).sum(0)
            sse=np.array([cost[np.arange(m),list(p)].sum() for p in perms])
            sigma2=max(sse.min()/(X.shape[0]*m),1e-6) if sigma_floor is None else max(sse.min()/(X.shape[0]*m),sigma_floor)
            w=np.exp(-(sse-sse.min())/(2*sigma2)); w/=w.sum()
            bp=perms[int(np.argmin(sse))]; new[ix]=np.array(bp)
            for pi,p in enumerate(perms):
                for a,k in enumerate(p): post[ix[a],k]+=w[pi]
        if (new==assign).all(): break
        assign=new
    return assign, post

# ---------------------------------------------------------------- final pipeline
def gap_threshold(v):
    s=np.sort(np.asarray(v,float)); k=int(np.argmax(np.diff(s))); return (s[k]+s[k+1])/2, float(np.diff(s)[k])

def sex_call(Ysc, xist):
    """Two independent one-dimensional calls (Y-linked score high => male; XIST high => female) split at the largest gap; consistent calls only."""
    ty,gy=gap_threshold(Ysc); tx,gx=gap_threshold(xist)
    cy=np.where(np.asarray(Ysc)>ty,'male','female'); cx=np.where(np.asarray(xist)>tx,'female','male')
    call=np.where(cy==cx,cy,'AMBIG')
    return call,(ty,gy,tx,gx)

def reconstruct(M, ds, sexcall, group_sizes_fn, doses, restarts=60, rounds=3, seed=1, n_top_probes=3000):
    """Label-free reconstruction. M: probes x arrays (sex-linked genes removed), ds: dose score, sexcall per array.
    group_sizes_fn(n_arrays_in_sex)->list of sizes. Returns donor group ids, dose index, posterior."""
    n=M.shape[1]; grp=np.full(n,-1); dose_idx=None
    dv=np.asarray(doses)
    resid_x=ds.copy()
    for rd in range(rounds):
        gid=0; newgrp=np.full(n,-1)
        for sx in ['female','male']:
            ix=np.where(sexcall==sx)[0]
            if len(ix)==0: continue
            sizes=group_sizes_fn(len(ix))
            if dose_idx is None:
                R=residualise_on(M[:,ix],ds[ix])
            else:
                # categorical dose-level means removed using current assignment, within current groups centre first
                R=M[:,ix].copy()
                for k in range(len(dv)):
                    sel=dose_idx[ix]==k
                    if sel.sum()>1: R[:,sel]-=R[:,sel].mean(1,keepdims=True)
            top=np.argsort(R.var(1))[-n_top_probes:]
            C=np.corrcoef(R[top].T)
            gp,s,frac=balanced_partition_sizes(C,sizes,restarts=restarts,seed=seed+rd)
            newgrp[ix]=gp+gid; gid+=len(sizes)
        grp=newgrp
        a,post=assign_doses2(M,grp,dv,init_score=ds)
        if dose_idx is not None and (a==dose_idx).all(): dose_idx=a; break
        dose_idx=a
    return grp,dose_idx,post

def loso_dose(M, groups, assign, doses, n_top=600):
    """Honest per-array dose confidence. For each group, dose profiles are re-learned WITHOUT that group (from the other groups' current assignments);
    the group's arrays are then scored over all injective dose assignments. Returns best dose index and, per array, LLR = (SSE of best assignment
    that gives this array a different dose - SSE of best assignment) / (2 sigma^2)."""
    G=np.asarray(groups); n=M.shape[1]; K=len(doses); sets=sorted(set(G))
    Z=M.copy()
    for s in sets:
        ix=np.where(G==s)[0]; Z[:,ix]-=Z[:,ix].mean(1,keepdims=True)
    best=np.zeros(n,int); llr=np.zeros(n)
    for s in sets:
        ix=np.where(G==s)[0]; trn=np.where(G!=s)[0]; m=len(ix)
        prof=np.stack([Z[:,trn[assign[trn]==k]].mean(1) for k in range(K)],1)
        top=np.argsort(prof.var(1))[-n_top:]; P=prof[top]
        # training residual variance
        tr_res=((Z[top][:,trn]-P[:,assign[trn]])**2).mean()
        X=Z[top][:,ix]; cost=((X[:,:,None]-P[:,None,:])**2).sum(0)
        perms=list(itertools.permutations(range(K),m))
        sse=np.array([cost[np.arange(m),list(p)].sum() for p in perms])
        i0=int(np.argmin(sse)); bp=perms[i0]
        sigma2=max(tr_res,sse[i0]/(X.shape[0]*m))
        for a in range(m):
            alt=min(sse[j] for j,p in enumerate(perms) if p[a]!=bp[a])
            llr[ix[a]]=(alt-sse[i0])/(2*sigma2); best[ix[a]]=bp[a]
    return best,llr

def rank_dose(M, groups, ds, K, n_top=500, B=500, seed=0):
    """Robust dose ordering within each donor group. Set-centre the data; take the n_top probes most correlated (|r|) with the a-priori dose score
    (also set-centred); dose index = sum_p r_p * z_p ; rank within group -> dose level. Bootstrap over probes gives the support (fraction of
    replicates giving the same rank) for every array."""
    G=np.asarray(groups); n=M.shape[1]; sets=sorted(set(G))
    Z=M.copy(); d=ds.copy().astype(float)
    for s in sets:
        ix=np.where(G==s)[0]; Z[:,ix]-=Z[:,ix].mean(1,keepdims=True); d[ix]-=d[ix].mean()
    Zs=(Z-Z.mean(1,keepdims=True))/(Z.std(1,keepdims=True)+1e-9)
    r=(Zs*((d-d.mean())/d.std())[None,:]).mean(1)
    top=np.argsort(-np.abs(r))[:n_top]
    w=r[top]
    def ranks(idx):
        index=(w[idx][:,None]*Zs[top][idx]).sum(0)
        out=np.zeros(n,int)
        for s in sets:
            ix=np.where(G==s)[0]; rk=rankdata(index[ix]).astype(int)-1
            m=len(ix)
            out[ix]=np.round(rk*(K-1)/max(m-1,1)).astype(int) if m<K else rk
        return out,index
    base,index=ranks(np.arange(len(top)))
    rng=np.random.default_rng(seed); sup=np.zeros(n); cnt=0
    for b in range(B):
        perm=rng.permutation(len(top)); halves=(perm[:len(top)//2],perm[len(top)//2:])
        for hv in halves:
            rb,_=ranks(hv); sup+=(rb==base); cnt+=1
    sup=sup/cnt
    return base, sup, index

from scipy.stats import norm
def rank_confidence(index, groups, rank, K):
    """Probability that an array's within-group rank is right, from the gaps to its neighbours in the dose index.
    sigma = pooled SD of the index around its group-rank means (set-centred)."""
    G=np.asarray(groups); n=len(index); idx=np.asarray(index,float).copy()
    for s in sorted(set(G)):
        ix=np.where(G==s)[0]; idx[ix]-=idx[ix].mean()
    res=np.zeros(n)
    for k in range(K):
        sel=rank==k
        if sel.sum()>1: res[sel]=idx[sel]-idx[sel].mean()
    sigma=res.std()
    P=np.ones(n)
    for s in sorted(set(G)):
        ix=np.where(G==s)[0]; order=ix[np.argsort(idx[ix])]
        for a,i in enumerate(order):
            for b in (a-1,a+1):
                if 0<=b<len(order):
                    gap=abs(idx[i]-idx[order[b]]); P[i]*=norm.cdf(gap/(sigma*np.sqrt(2)))
    return P, sigma
