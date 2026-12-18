"""V7-I: recompute group-mean differences from NASA's separate normalised-expression table, using NASA's SampleTable sample->group assignment,
and compare with the DE table's Log2fc_(A)v(B) column for EVERY contrast. Streams DE tables in row chunks.
usage: i1_sign_check.py <out.csv> <worker> <nworkers> [random60 <seed>]
Per contrast row output: sign agreement among strong genes, correlation, slope, fraction exactly-zero fold changes, fraction significant, header completeness, reversal pair check."""
import sys, os, re, csv, glob, math, random, collections, time
import numpy as np, pandas as pd
ROOT='<project>'
D=ROOT+'/research_notes/NASA record verification/v7_metadata_values/checks/'
out=sys.argv[1]; wk=int(sys.argv[2]); nw=int(sys.argv[3]); mode=sys.argv[4] if len(sys.argv)>4 else 'all'
pairs=list(csv.DictReader(open(D+'i0_pairs.csv')))
if mode=='random60':
    seed=int(sys.argv[5]); rng=random.Random(seed)
    studies=sorted({p['study'] for p in pairs if p['norm']}); pick=set(rng.sample(studies,60))
    pairs=[p for p in pairs if p['study'] in pick]
if mode.startswith('study:'):
    pairs=[p for p in pairs if p['study'] in mode[6:].split(',')]
pairs=[p for p in pairs if p['norm']]
pairs=pairs[wk::nw]
def make_names(s): return re.sub(r'[^\w.]','.',s,flags=re.U)
def load_groups(d,de_samples,pre,rawgroups=()):
    """return dict sample-> group label (processed or raw) from the best SampleTable"""
    best=None
    for f in sorted(glob.glob(d+'/*SampleTable*.csv')):
        try: t=pd.read_csv(f,dtype=str)
        except Exception: continue
        if t.shape[1]<2: continue
        ids=t.iloc[:,0].tolist(); grp=t.iloc[:,1].tolist()
        m=dict(zip(ids,grp)); ov=len(set(ids)&set(de_samples))
        labs=set(grp); res=sum(1 for g in rawgroups if g in labs or make_names(g) in labs or '('+g+')' in labs)
        score=(res,ov,'GL' in os.path.basename(f))
        if best is None or score>best[3]: best=(ov,m,os.path.basename(f),score)
    return best
def chunks_iter(path,usecols,size):
    return pd.read_csv(path,usecols=usecols,chunksize=size,low_memory=False)
fh=open(out,'w',newline=''); W=None
for p in pairs:
    t0=time.time()
    d=f"{ROOT}/data/{p['study']}"; de=d+'/'+p['de']; nf=d+'/'+p['norm']
    hdr=list(pd.read_csv(de,nrows=0).columns); nh=list(pd.read_csv(nf,nrows=0).columns)
    # contrasts
    cons=collections.OrderedDict()
    for c in hdr:
        m=re.match(r'^(Log2fc|Stat|T\.stat|P\.value|Adj\.p\.value)_\((.*)\)v\((.*)\)$',c)
        if m: cons.setdefault((m.group(2),m.group(3)),{})[m.group(1)]=c
    is_count='Normalized_Counts' in p['norm']
    de_samples=[c for c in hdr if c in set(nh)]
    best=load_groups(d,de_samples,'',{g for ab in cons for g in ab})
    row0=dict(study=p['study'],de_file=p['de'],norm_file=p['norm'],scale='counts' if is_count else 'log',n_contrasts=len(cons))
    if best is None or best[0]<2 or not cons:
        row0.update(contrast='',status='NO_SAMPLETABLE_OR_NO_CONTRASTS'); 
        open(out+'.skipped.csv','a').write(','.join(f'"{row0.get(k,"")}"' for k in ['study','de_file','norm_file','scale','n_contrasts','contrast','status'])+'\n'); continue
    gmap=best[1]
    # group labels: processed (RNAseq) or raw '(A)' (array)
    def lab(g):
        return {g,make_names(g),'('+g+')'}
    samp=[s for s in de_samples if s in gmap]
    glabel={s:gmap[s] for s in samp}
    # keys: composite of id columns present in both files; alignment is positional if ids match, else by composite key
    idc=[c for c in ('ENSEMBL','ProbesetID','ProbeUID','ProbeName','ID','SYMBOL') if c in hdr and c in nh]
    if not idc:
        idc=[hdr[0]]; nid=[nh[0]]
    else: nid=idc
    keycol=idc[0]
    normfull=pd.read_csv(nf,usecols=list(dict.fromkeys(nid+samp)),dtype={c:str for c in nid},low_memory=False)
    normids=normfull[nid].fillna('NA').agg('|'.join,axis=1).values
    normdf=normfull[samp].astype('float32')
    nrow_norm=len(normdf)
    # assign each contrast group to sample list
    cl=list(cons.keys()); 
    grp_samples={}
    status={}
    for (a,b) in cl:
        for g in (a,b):
            if g in grp_samples: continue
            labs=lab(g)
            ss=[s for s in samp if glabel[s] in labs]
            grp_samples[g]=ss
    uniq=list(grp_samples.keys())
    gi={g:i for i,g in enumerate(uniq)}
    ncols=len(uniq)
    # membership matrix samples x groups
    S=np.zeros((len(samp),ncols),dtype='float32')
    for g,ss in grp_samples.items():
        for s in ss: S[samp.index(s),gi[g]]=1
    nS=S.sum(0); 
    ai=np.array([gi[a] for a,b in cl]); bi=np.array([gi[b] for a,b in cl])
    lcols=[cons[c].get('Log2fc') for c in cl]; pcols=[cons[c].get('Adj.p.value') for c in cl]
    have_l=np.array([c is not None for c in lcols]); 
    use=[c for c in lcols if c]+[c for c in pcols if c]
    cnt=collections.defaultdict(lambda: np.zeros(len(cl),dtype='float64'))
    first=True; revcheck=None; dup=None; sampdiff=None; nrows=0
    pos=0; align_bad=0; align_mode='positional'
    lookup=None
    for ch in pd.read_csv(de,usecols=list(dict.fromkeys(idc+use+samp)),chunksize=4000,low_memory=False,dtype={c:str for c in idc}):
        ids=ch[idc].fillna('NA').agg('|'.join,axis=1).values
        if align_mode=='positional' and pos+len(ch)<=nrow_norm and (normids[pos:pos+len(ch)]==ids).all():
            X=normdf.values[pos:pos+len(ch)]
        else:
            if align_mode=='positional':
                align_mode='keyed'
                lookup=pd.Series(np.arange(nrow_norm),index=normids); lookup=lookup[~lookup.index.duplicated()]
            ix=lookup.reindex(ids).values
            X=np.where(np.isnan(ix)[:,None],np.nan,normdf.values[np.nan_to_num(ix).astype(int)])
        pos+=len(ch)
        miss=np.isnan(X).all(1)
        GM=(X@S)/np.maximum(nS,1)   # group means (counts or log)
        if is_count:
            # mean of counts, DESeq2 pseudocount +1 as in NASA's pipeline
            Dd=np.log2((GM[:,ai]+1)/(GM[:,bi]+1)); lowexp=np.minimum(GM[:,ai],GM[:,bi])<10
            thr=1.0
        else:
            Dd=GM[:,ai]-GM[:,bi]; lowexp=np.zeros_like(Dd,dtype=bool); thr=0.5
        L=np.full(Dd.shape,np.nan,dtype='float64')
        for j,c in enumerate(lcols):
            if c: L[:,j]=pd.to_numeric(ch[c],errors='coerce').values
        P=np.full(Dd.shape,np.nan)
        for j,c in enumerate(pcols):
            if c: P[:,j]=pd.to_numeric(ch[c],errors='coerce').values
        fin=np.isfinite(L)&np.isfinite(Dd)
        cnt['n_rows_total'][:]+=len(ch)
        cnt['n_lfc_nan'][:]+=(~np.isfinite(L)).sum(0)
        cnt['n_lfc_exact0'][:]+=(np.isfinite(L)&(L==0)).sum(0)
        cnt['n_lfc_abs_lt1e3'][:]+=(np.isfinite(L)&(np.abs(L)<1e-3)).sum(0)
        cnt['n_sig'][:]+=(np.isfinite(P)&(P<0.05)).sum(0)
        cnt['n_p'][:]+=np.isfinite(P).sum(0)
        cnt['n_sig_lfc1'][:]+=(np.isfinite(P)&(P<0.05)&np.isfinite(L)&(np.abs(L)>=1)).sum(0)
        cnt['n_cmp'][:]+=fin.sum(0)
        strong=fin&(np.abs(Dd)>=thr)&(~lowexp)
        cnt['n_strong'][:]+=strong.sum(0)
        cnt['n_agree'][:]+=(strong&(np.sign(L)==np.sign(Dd))).sum(0)
        cnt['n_disagree'][:]+=(strong&(np.sign(L)==-np.sign(Dd))).sum(0)
        cnt['n_strong_lfc0'][:]+=(strong&(L==0)).sum(0)
        # sig & strong-by-lfc: sign agreement among significant genes (|L|>=1) using recomputed d with any magnitude
        sg=fin&np.isfinite(P)&(P<0.05)&(np.abs(L)>=1)&(~lowexp)
        cnt['n_sigstrong'][:]+=sg.sum(0)
        cnt['n_sigstrong_agree'][:]+=(sg&(np.sign(Dd)==np.sign(L))).sum(0)
        cnt['n_sigstrong_dis'][:]+=(sg&(np.sign(Dd)==-np.sign(L))).sum(0)
        # Pearson accumulators on genes with both finite and not lowexp
        m=fin&(~lowexp)
        x=np.where(m,Dd,0); y=np.where(m,L,0)
        cnt['n_m'][:]+=m.sum(0); cnt['sx'][:]+=x.sum(0); cnt['sy'][:]+=y.sum(0); cnt['sxx'][:]+=(x*x).sum(0); cnt['syy'][:]+=(y*y).sum(0); cnt['sxy'][:]+=(x*y).sum(0)
        if first:
            first=False
            # reverse-pair and duplicate checks on first chunk
            idx={c:j for j,c in enumerate(cl)}
            rev=np.full(len(cl),np.nan); dupf=np.zeros(len(cl),dtype=bool)
            for j,(a,b) in enumerate(cl):
                k=idx.get((b,a))
                if k is not None and have_l[j] and have_l[k]:
                    u=L[:,j]; v=L[:,k]; mm=np.isfinite(u)&np.isfinite(v)
                    rev[j]=np.nanmax(np.abs(u[mm]+v[mm])) if mm.any() else np.nan
            # duplicated columns (identical across non-reverse contrasts): hash rounded
            hs=collections.defaultdict(list)
            for j in range(len(cl)):
                if have_l[j] and np.isfinite(L[:,j]).sum()>50 and np.nanstd(L[:,j])>0:
                    hs[hash(np.round(L[:,j],6).tobytes())].append(j)
            for v_ in hs.values():
                if len(v_)>1:
                    for j in v_: dupf[j]=True
            revcheck=rev; dup=dupf
            # DE table's own sample columns vs norm file
            sd=0.0
            for s in samp[:6]:
                a_=pd.to_numeric(ch[s],errors='coerce').values; b_=X[:,samp.index(s)]
                mm=np.isfinite(a_)&np.isfinite(b_)
                if mm.any(): sd=max(sd,float(np.abs(a_[mm]-b_[mm]).max()))
            sampdiff=sd; cov=float((~miss).mean())
        nrows+=len(ch)
    for j,(a,b) in enumerate(cl):
        n=cnt['n_m'][j]
        if n>2:
            mx=cnt['sx'][j]/n; my=cnt['sy'][j]/n
            vx=cnt['sxx'][j]/n-mx*mx; vy=cnt['syy'][j]/n-my*my; cv=cnt['sxy'][j]/n-mx*my
            r=cv/math.sqrt(vx*vy) if vx>0 and vy>0 else float('nan'); slope=cv/vx if vx>0 else float('nan')
        else: r=slope=float('nan')
        st=[]
        if not have_l[j]: st.append('NO_LOG2FC_COLUMN')
        for k in ('Stat','P.value','Adj.p.value'):
            if k not in cons[(a,b)] and not (k=='Stat' and 'T.stat' in cons[(a,b)]): st.append('MISSING_'+k)
        if len(grp_samples[a])==0: st.append('GROUP_A_NOT_IN_SAMPLETABLE')
        if len(grp_samples[b])==0: st.append('GROUP_B_NOT_IN_SAMPLETABLE')
        ns=cnt['n_strong'][j]
        if ns>=20 and cnt['n_disagree'][j]/ns>0.5: st.append('SIGN_REVERSED_MOST_STRONG_GENES')
        elif ns>=20 and cnt['n_disagree'][j]>0: st.append('SOME_SIGN_DISAGREEMENT')
        if cnt['n_cmp'][j]>0 and cnt['n_lfc_exact0'][j]/max(cnt['n_cmp'][j],1)>0.5: st.append('MOST_LFC_EXACTLY_ZERO')
        if cnt['n_p'][j]>0 and cnt['n_sig'][j]/cnt['n_p'][j]>0.8: st.append('OVER80PCT_SIGNIFICANT')
        if dup is not None and dup[j]: st.append('DUPLICATE_LFC_COLUMN')
        if revcheck is not None and np.isfinite(revcheck[j]) and revcheck[j]>1e-6: st.append('REVERSE_CONTRAST_NOT_NEGATIVE')
        row=dict(row0); row.update(contrast=f'({a})v({b})',group_A=a,group_B=b,n_A=len(grp_samples[a]),n_B=len(grp_samples[b]),
            n_genes=int(cnt['n_rows_total'][j]),n_compared=int(cnt['n_cmp'][j]),n_lfc_nan=int(cnt['n_lfc_nan'][j]),
            frac_lfc_exact0=round(cnt['n_lfc_exact0'][j]/max(cnt['n_rows_total'][j],1),5),frac_lfc_abs_lt1e3=round(cnt['n_lfc_abs_lt1e3'][j]/max(cnt['n_rows_total'][j],1),5),
            frac_sig_padj05=round(cnt['n_sig'][j]/cnt['n_p'][j],5) if cnt['n_p'][j] else '',n_sig=int(cnt['n_sig'][j]),
            n_strong=int(ns),n_agree=int(cnt['n_agree'][j]),n_disagree=int(cnt['n_disagree'][j]),n_strong_lfc0=int(cnt['n_strong_lfc0'][j]),
            n_sigstrong=int(cnt['n_sigstrong'][j]),n_sigstrong_agree=int(cnt['n_sigstrong_agree'][j]),n_sigstrong_dis=int(cnt['n_sigstrong_dis'][j]),
            pearson_r=round(r,4) if r==r else '',slope=round(slope,4) if slope==slope else '',
            max_abs_reverse_sum=round(float(revcheck[j]),8) if revcheck is not None and np.isfinite(revcheck[j]) else '',
            max_abs_de_vs_norm_sample_diff=round(sampdiff,6) if sampdiff is not None else '',norm_row_coverage=round(cov,4),
            sampletable=best[2],align=align_mode,status=';'.join(st) if st else 'OK')
        if W is None:
            W=csv.DictWriter(fh,fieldnames=list(row.keys())); W.writeheader()
        W.writerow(row)
    fh.flush()
    print(p['study'],p['de'],len(cl),'contrasts',round(time.time()-t0,1),'s',flush=True)
fh.close()
