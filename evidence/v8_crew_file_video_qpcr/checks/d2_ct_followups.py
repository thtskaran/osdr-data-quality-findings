import re, itertools, numpy as np, pandas as pd, sys
from scipy import stats
sys.path.insert(0,'<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks')
BASE='<project>/'
exec(open(BASE+'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d1_ct_analysis.py').read().split("analyse('OSD970_WAT'")[0])
HK=['Actb','B2m','Gapdh','Gusb','Hsp90ab1']
rng=np.random.default_rng(1)
def get(name):
    df=load_wat() if name=='WAT' else load_bat(); X,cols=prep(df); gr=np.array(['G' if c.startswith('Ground') else 'F' for c in cols]); return X,cols,gr
for name,tab in [('WAT',2),('BAT',1)]:
    X,cols,gr=get(name); genes=[s for s in X.index if s not in HK]
    print('\n'+'='*20,name)
    # (i) geNorm M for HK
    hk=X.loc[HK]; 
    M={}
    for h in HK:
        sd=[ (hk.loc[h]-hk.loc[o]).std() for o in HK if o!=h]; M[h]=np.mean(sd)
    print('geNorm-style stability M (lower=more stable; <0.5 good): ',{k:round(v,2) for k,v in M.items()})
    for grp,lab in [('G','ground'),('F','flight')]:
        h=hk.loc[:,gr==grp]; print('  within %s only:'%lab,{k:round(np.mean([ (h.loc[k]-h.loc[o]).std() for o in HK if o!=k]),2) for k in HK})
    # (ii) shift vs abundance
    G=X.loc[genes]; d=G.loc[:,gr=='F'].mean(axis=1)-G.loc[:,gr=='G'].mean(axis=1); m=G.mean(axis=1)
    r,p=stats.spearmanr(m,d); sl=np.polyfit(m,d,1)
    print('(ii) per-gene shift (F-G) vs mean Ct: Spearman %.3f p=%.3g; slope %.3f cycles per cycle'%(r,p,sl[0]))
    print('     shift for genes in Ct tertiles (low Ct=abundant):',[round(float(x),2) for x in d.groupby(pd.qcut(m,3,labels=False)).median()])
    # (iii) leave-out sensitivity
    ps=pd.DataFrame({'g':gr,'hk2':X.loc[['Gusb','Actb']].mean(axis=0).values,'hk5':X.loc[HK].mean(axis=0).values,'med':X.loc[genes].median(axis=0).values},index=cols)
    def diffs(sub):
        a=sub[sub.g=='F']; b=sub[sub.g=='G']
        return (a.hk2.mean()-b.hk2.mean(),a.hk5.mean()-b.hk5.mean(),a.med.mean()-b.med.mean())
    print('(iii) group shifts F-G [Gusb+Actb, 5HK, median other genes]: all samples',np.round(diffs(ps),2))
    for lo in ([c for c in cols if c in ('Flight #25','Flight #30','Ground ctl #36')],[c for c in cols if c in ('Flight #25','Flight #30')],[c for c in cols if c in ('Ground ctl #36',)]):
        if lo: print('     excluding',lo,np.round(diffs(ps.drop(index=lo)),2))
    # (iv) bootstrap of (Gusb+Actb shift) - (median other shift)
    bs=[]
    F=ps[ps.g=='F']; Gd=ps[ps.g=='G']
    for _ in range(10000):
        f=F.sample(len(F),replace=True,random_state=int(rng.integers(1e9))); g=Gd.sample(len(Gd),replace=True,random_state=int(rng.integers(1e9)))
        bs.append((f.hk2-f.med).mean()-(g.hk2-g.med).mean())
    bs=np.array(bs); print('(iv) HK(Gusb+Actb)-minus-median-others, flight minus ground: %.2f cycles, bootstrap 95%% CI [%.2f, %.2f]'%(((F.hk2-F.med).mean()-(Gd.hk2-Gd.med).mean()),*np.percentile(bs,[2.5,97.5])))
    # (v) best n=6 subsets vs paper
    pap=parse_paper(tab)
    Gc=[c for c in cols if c.startswith('Ground')]; Fc=[c for c in cols if c.startswith('Flight')]
    ref=X.loc[['Gusb','Actb']].mean(axis=0); dd=X.sub(ref,axis=1)
    best=[]
    gl=[s for s in genes if s in pap]; pv=np.array([np.sign(pap[s])*np.log2(abs(pap[s])) if abs(pap[s])>=1 else 0 for s in gl])
    # paper uses fold regulation (-1/FC); convert paper to log2FC
    pv=np.array([np.log2(pap[s]) if pap[s]>=1 else -np.log2(-pap[s]) if pap[s]<=-1 else 0 for s in gl])
    for gs in itertools.combinations(Gc,6):
        for fs in itertools.combinations(Fc,6):
            lf=-(dd.loc[gl,list(fs)].mean(axis=1)-dd.loc[gl,list(gs)].mean(axis=1)).values
            ok=~np.isnan(lf); rm=np.sqrt(np.nanmean((lf[ok]-pv[ok])**2)); best.append((rm,gs,fs))
    best.sort(key=lambda x:x[0])
    allr=np.sqrt(np.nanmean((-(dd.loc[gl,Fc].mean(axis=1)-dd.loc[gl,Gc].mean(axis=1)).values-pv)**2))
    print('(v) RMSE (log2FC) between paper Table %d and my reproduction: all 8+8 = %.3f ; best 6+6 subset = %.3f'%(tab,allr,best[0][0]))
    print('    best subset: ground',[c.replace('Ground ctl ','') for c in best[0][1]],'flight',[c.replace('Flight ','') for c in best[0][2]],' | 2nd best RMSE %.3f, 10th %.3f, median %.3f'%(best[1][0],best[9][0],np.median([b[0] for b in best])))
    print('    excluded by best subset: ground',[c for c in Gc if c not in best[0][1]],'flight',[c for c in Fc if c not in best[0][2]])
