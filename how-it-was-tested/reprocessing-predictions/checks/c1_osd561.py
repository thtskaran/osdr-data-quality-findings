import pandas as pd, numpy as np, re, itertools
from scipy import stats
OUT='how-it-was-tested/reprocessing-predictions/checks/'
cfg={'OSD-561':('OSD-561','GLDS-556',['FO11','FO12','FO13','FO15','FO18'],[]),'OSD-562':('OSD-562','GLDS-557',['FO18','FY10'],['GO20'])}
def bh(p):
    p=np.asarray(p,float); p=np.nan_to_num(p,nan=1.0); o=np.argsort(p); n=len(p); c=np.minimum.accumulate((p[o]*n/np.arange(1,n+1))[::-1])[::-1]; q=np.empty(n); q[o]=np.minimum(c,1); return q
for osd,(dirn,g,dis_flt,dis_gc) in cfg.items():
    print('=====',osd)
    V=pd.read_csv(f'data/{dirn}/{g}_rna_seq_VST_Counts_GLbulkRNAseq.csv',index_col=0)
    st=pd.read_csv(f'data/{dirn}/{g}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0)
    meta=pd.DataFrame({'s':V.columns}); 
    P=re.compile(r'RRRM2_\w+?_(FLT|GC)_(ISS-T|LAR)_(OLD|YNG)_([FG][OY]\d+)')
    rows=[P.match(s).groups() for s in V.columns]; meta[['arm','cohort','age','id']]=rows
    meta['nasa']=[st.loc[s,'condition'] for s in V.columns]
    meta['disputed']=meta.id.isin(dis_flt+dis_gc)&(meta.cohort=='ISS-T')
    print(meta.to_string())
    expr=V.mean(axis=1)>=6
    Vx=V[expr]; print('genes with mean VST>=6:',len(Vx))
    # P8a: train young ISS-T flight 'On ISS' (undisputed) vs young LAR flight
    tr_i=meta[(meta.arm=='FLT')&(meta.cohort=='ISS-T')&(meta.age=='YNG')&(~meta.disputed)&meta.nasa.str.contains('On.ISS')].s.tolist()
    tr_l=meta[(meta.arm=='FLT')&(meta.cohort=='LAR')&(meta.age=='YNG')].s.tolist()
    print('train ISS-T young On ISS:',len(tr_i),' LAR young flight:',len(tr_l))
    def build(a,b):
        t=stats.ttest_ind(Vx[a],Vx[b],axis=1,equal_var=False).statistic; t=pd.Series(np.nan_to_num(t),index=Vx.index); g=t.abs().sort_values(ascending=False).head(300).index
        return g,Vx.loc[g,a].mean(axis=1),Vx.loc[g,b].mean(axis=1)
    def score(s,g,ma,mb):
        w=(ma-mb); mid=(ma+mb)/2; return float(((Vx.loc[g,s]-mid)*w).sum()/np.sqrt((w**2).sum()))  # >0 => ISS-T side
    loo=[]
    for s in tr_i+tr_l:
        a=[x for x in tr_i if x!=s]; b=[x for x in tr_l if x!=s]; g_,ma,mb=build(a,b); sc=score(s,g_,ma,mb); loo.append((s,1 if s in tr_i else 0,sc))
    loo=pd.DataFrame(loo,columns=['s','truth_ISS','score']); loo['pred']=(loo.score>0).astype(int); print('LOO within training (young): errors %d/%d'%((loo.pred!=loo.truth_ISS).sum(),len(loo)))
    g_,ma,mb=build(tr_i,tr_l)
    rest=meta[~meta.s.isin(tr_i+tr_l)].copy(); rest['score']=[score(s,g_,ma,mb) for s in rest.s]
    rest['side']=np.where(rest.score>0,'ISS-T side','LAR side')
    print(rest[['s','arm','cohort','age','nasa','disputed','score','side']].sort_values(['cohort','arm','age']).to_string())
    und=rest[(~rest.disputed)]; ok=((und.side=='ISS-T side')==(und.cohort=='ISS-T'))
    print('undisputed OLD+GC samples not in training: route side correct %d/%d (by cohort name)'%(ok.sum(),len(und)))
    dd=rest[rest.disputed]; print('disputed rows:',dd[['s','score','side']].to_string())
    rest.to_csv(OUT+f'c1_{osd}_route_scores.csv',index=False)
    # exact permutation p for the 4 disputed flight being on ISS-T side: compare to scores of undisputed LAR flight olds
    # P8b regroup
    def welch(a,b):
        t=stats.ttest_ind(V[a],V[b],axis=1,equal_var=False); d=V[a].mean(axis=1)-V[b].mean(axis=1); q=bh(t.pvalue); return d,q
    S=lambda f: meta[f].s.tolist()
    nasa_f=S(meta.nasa.str.startswith('29.week...Space.Flight...On.Earth')); nasa_g=S(meta.nasa.str.startswith('29.week...Ground.Control...On.Earth'))
    nasa_on=S(meta.nasa.str.startswith('29.week...Space.Flight...On.ISS'))
    old=meta.age=='OLD'
    c_i=S(old&(meta.arm=='FLT')&(meta.cohort=='ISS-T')); c_g=S(old&(meta.arm=='GC')&(meta.cohort=='ISS-T')); l_f=S(old&(meta.arm=='FLT')&(meta.cohort=='LAR')); l_g=S(old&(meta.arm=='GC')&(meta.cohort=='LAR'))
    comps={'NASA 29wk flight On Earth v ground On Earth':(nasa_f,nasa_g),'corrected ISS-T old flight v ISS-T old ground':(c_i,c_g),'LAR old flight v LAR old ground':(l_f,l_g),'route: ISS-T old flight v LAR old flight':(c_i,l_f),'route: ISS-T old ground v LAR old ground':(c_g,l_g)}
    if nasa_on: comps['NASA 29wk flight On ISS v ground On Earth']=(nasa_on,nasa_g)
    res=[]
    for k,(a,b) in comps.items():
        d,q=welch(a,b); print(f'{k}: n {len(a)} v {len(b)}; genes BH<0.05: {(q<0.05).sum()}; |log2FC|>0.5 & BH<0.05: {((q<0.05)&(d.abs()>0.5)).sum()}')
        res.append((k,len(a),len(b),int((q<0.05).sum()))); comps[k]=(a,b,d)
    # compare with NASA's published log2fc for NASA's contrast
    D=pd.read_csv(f'data/{d_}/{g}_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=lambda c: c in('ENSEMBL','SYMBOL') or c.startswith('Log2fc_') or c.startswith('Adj.p.value_'),low_memory=False) if False else None
    pd.DataFrame(res,columns=['comparison','n_a','n_b','n_BH05']).to_csv(OUT+f'c1_{osd}_regroup_counts.csv',index=False)
    # NASA published
    hdr=pd.read_csv(f'data/{dirn}/{g}_rna_seq_differential_expression_GLbulkRNAseq.csv',nrows=1).columns
    lc=[c for c in hdr if c.startswith('Log2fc_') and '29 week & Space Flight & On Earth' in c and '29 week & Ground Control & On Earth' in c]; print('NASA contrast columns:',lc)
    if lc:
        D=pd.read_csv(f'data/{dirn}/{g}_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=[hdr[0]]+lc+[c.replace('Log2fc_','Adj.p.value_') for c in lc],index_col=0)
        a,b,dnasa=comps['NASA 29wk flight On Earth v ground On Earth']; j=dnasa.index.intersection(D.index)
        sign=-1 if lc[0].startswith('Log2fc_(29 week & Ground') else 1
        r=stats.pearsonr(dnasa[j],sign*D.loc[j,lc[0]])[0]; print('my NASA-grouping log2FC (VST diff) vs NASA published: r=%.3f (n genes %d); NASA contrast BH<0.05: %d'%(r,len(j),(D[lc[0].replace('Log2fc_','Adj.p.value_')]<0.05).sum()))
        a2,b2,dcor=comps['corrected ISS-T old flight v ISS-T old ground']; j2=dcor.index.intersection(D.index)
        print('corrected ISS-T contrast vs NASA published (flight On Earth v GC On Earth): r=%.3f ; corrected vs my NASA-grouping r=%.3f'%(stats.pearsonr(dcor[j2],sign*D.loc[j2,lc[0]])[0],stats.pearsonr(dcor[j2],dnasa[j2])[0]))
