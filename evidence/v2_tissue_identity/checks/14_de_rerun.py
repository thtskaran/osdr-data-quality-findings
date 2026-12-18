"""Effect of the flagged samples on flight-vs-ground (or the study's primary two-group) comparison.
Simple stated method: per gene Welch t-test on log2((count+0.5)/(library size)*1e6) of the NASA-used samples (those in NASA's SampleTable), genes with mean CPM>=1
in at least one group; Benjamini-Hochberg FDR; 'significant' = FDR<0.05. Run with all samples and without the flagged ones; count genes whose status changes.
Also reports how many genes NASA's own DESeq2 table calls significant (Adj.p.value<0.05) for the same contrast, and the overlap with this method, to show that the method is comparable."""
import sys, re
import numpy as np, pandas as pd
from scipy import stats
ROOT='<project>'
X=ROOT+'/external/verification/v2_tissue_identity/'
def bh(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); q=np.empty(n); q[o]=np.minimum.accumulate((p[o]*n/np.arange(1,n+1))[::-1])[::-1]; return np.minimum(q,1)
def load(study,pref,countsfile=None):
    d=f'{ROOT}/data/{study}/'
    cf=countsfile or f'{pref}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv'
    C=pd.read_csv(d+cf,index_col=0)
    C.index=[str(i).split('.')[0] for i in C.index]
    st=pd.read_csv(d+f'{pref}_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0).iloc[:,0]
    return C,st
def sizefactors(C):
    L=np.log(C.where(C>0))
    ref=L.mean(axis=1)               # log geometric mean over samples using only genes>0 in all samples
    ok=(C>0).all(axis=1)
    return np.exp((L[ok].sub(ref[ok],axis=0)).median(axis=0))
def fit(C,cond,A,B,drop=()):
    """Simplified DESeq2-like analysis (stated method): median-of-ratios size factors; y=log2(count/sf+8); one-factor model over ALL groups of the study
    (condition from NASA's SampleTable; pooled residual variance as in NASA's multi-group model); empirical-Bayes shrinkage of gene variances towards the
    median (prior df 4); moderated t for mean(A)-mean(B); Benjamini-Hochberg. Genes with mean normalised count < 10 are not tested."""
    keep=[c for c in cond.index if c in C.columns and c not in drop]
    C=C[keep]; cond=cond[keep]
    sf=sizefactors(C)
    N=C/sf
    y=np.log2(N+8)
    ok=N.mean(axis=1)>=10
    y=y[ok]
    groups=cond.unique()
    resid=[];df=0
    means={}
    for g in groups:
        cols=cond.index[cond==g]
        yy=y[cols]
        means[g]=yy.mean(axis=1)
        if len(cols)>1:
            resid.append(((yy.sub(means[g],axis=0))**2).sum(axis=1)); df+=len(cols)-1
    s2=sum(resid)/df
    d0=4.0; s0=s2.median()
    s2m=(d0*s0+df*s2)/(d0+df)
    a=[c for c in A if c in keep]; b=[c for c in B if c in keep]
    lfc=y[a].mean(axis=1)-y[b].mean(axis=1)
    se=np.sqrt(s2m*(1/len(a)+1/len(b)))
    t=lfc/se
    p=2*stats.t.sf(np.abs(t),d0+df)
    return pd.DataFrame({'lfc':lfc,'p':p,'q':bh(p)}),len(a),len(b),df
SPECS=[
 ('OSD-244','GLDS-244','[claimed samples only] FLT ISS 60d vs GC 60d',r'Space.Flight....60.day',r'Ground.Control....60.day',['Mmus_C57-6T_TMS_FLT_ISS-T_Rep8_F8'],'(Ground Control & ~60 day & On Earth & Carcass)v(Space Flight & ~60 day & On ISS & Carcass)'),
 ('OSD-244','GLDS-244','[claimed samples only] FLT 30d vs GC 30d',r'Space.Flight....30.day',r'Ground.Control....30.day',['Mmus_C57-6T_TMS_FLT_LAR_Rep3_F4','Mmus_C57-6T_TMS_FLT_LAR_Rep7_F8'],'(Ground Control & ~30 day & On Earth & Upon euthanasia)v(Space Flight & ~30 day & On Earth & Upon euthanasia)'),
 ('OSD-515','GLDS-515','[F7-F9 only] FLT vs VIV (thymus, RR23)',r'^Space.Flight$',r'^Vivarium.Control$',['RR23_TMS_FLT_F7','RR23_TMS_FLT_F8','RR23_TMS_FLT_F9'],'(Space Flight)v(Vivarium Control)'),
 ('OSD-949','GLDS-774','AMPK mKO female HU vs normally loaded, soleus',r'AMPKalpha.mKO...Female...Hindlimb',r'AMPKalpha.mKO...Female...Normally',['GSM7711936'],None),
 # study, prefix, label, regex groupA(flight-like), regex groupB(ground-like), samples to drop, nasa contrast name
 ('OSD-244','GLDS-244','FLT ISS 60d carcass vs GC 60d carcass',r'Space.Flight....60.day',r'Ground.Control....60.day',
   ['Mmus_C57-6T_TMS_FLT_ISS-T_Rep8_F8','Mmus_C57-6T_TMS_BSL_ISS-T_Rep2_B2','Mmus_C57-6T_TMS_FLT_ISS-T_Rep4_F4','Mmus_C57-6T_TMS_GC_ISS-T_Rep4_G4'],
   '(Ground Control & ~60 day & On Earth & Carcass)v(Space Flight & ~60 day & On ISS & Carcass)'),
 ('OSD-244','GLDS-244','FLT 30d (live return) vs GC 30d',r'Space.Flight....30.day',r'Ground.Control....30.day',
   ['Mmus_C57-6T_TMS_FLT_LAR_Rep3_F4','Mmus_C57-6T_TMS_FLT_LAR_Rep7_F8','Mmus_C57-6T_TMS_FLT_LAR_Rep4_F5','Mmus_C57-6T_TMS_FLT_LAR_Rep2_F2'],
   '(Ground Control & ~30 day & On Earth & Upon euthanasia)v(Space Flight & ~30 day & On Earth & Upon euthanasia)'),
 ('OSD-248','GLDS-248','FLT ISS 60d carcass vs GC 60d carcass (lung)',r'Space.Flight....60.day',r'Ground.Control....60.day',
   ['Mmus_C57-6T_LNG_GC_ISS-T_Rep4_G4','Mmus_C57-6T_LNG_GC_ISS-T_Rep6_G6'],
   '(Ground Control & ~60 day & On Earth & Carcass)v(Space Flight & ~60 day & On ISS & Carcass)'),
 ('OSD-576','GLDS-570','FLT vs VIV (tibialis anterior)',r'^Space.Flight$',r'^Vivarium.Control$',['RR23_R-TA_VIV_V1'],'(Space Flight)v(Vivarium Control)'),
 ('OSD-576','GLDS-570','GC vs VIV (tibialis anterior)',r'^Ground.Control$',r'^Vivarium.Control$',['RR23_R-TA_VIV_V1'],'(Ground Control)v(Vivarium Control)'),
 ('OSD-515','GLDS-515','FLT vs GC (thymus, RR23)',r'^Space.Flight$',r'^Ground.Control$',['RR23_TMS_FLT_F7','RR23_TMS_FLT_F8','RR23_TMS_FLT_F9'],'(Ground Control)v(Space Flight)'),
 ('OSD-515','GLDS-515','FLT vs VIV (thymus, RR23)',r'^Space.Flight$',r'^Vivarium.Control$',['RR23_TMS_FLT_F7','RR23_TMS_FLT_F8','RR23_TMS_FLT_F9','RR23_TMS_VIV_V7','RR23_TMS_VIV_V9'],'(Space Flight)v(Vivarium Control)'),
 ('OSD-379','GLDS-379','FLT vs GC LAR young 40d (liver)',r'Space.Flight....40.day...On.Earth...Upon.euthanasia...10.to.12',r'Ground.Control....40.day...On.Earth...Upon.euthanasia...10.to.12',['RR8_LVR_GC_LAR_YNG_GL5'],
   '(Ground Control & ~40 day & On Earth & Upon euthanasia & 10 to 12 week)v(Space Flight & ~40 day & On Earth & Upon euthanasia & 10 to 12 week)'),
 ('OSD-273','GLDS-273','whole carcass cryochiller vs whole carcass LN2 (liver preservation)',r'^Whole.Carcass...Cryochiller',r'^Whole.Carcass...Liquid.Nitrogen',['Mmus_C57-6J_LVR_WCar_CryoC_FirstSet_Rep4_M83'],None),
 ('OSD-563','GLDS-568','FLT vs GC (cerebellum)',r'^Space.Flight$',r'^Ground.Control$',['RR10_Cb_FLT_WT_F1'],'(Ground Control)v(Space Flight)'),
]
rows=[]
for study,pref,label,ra,rb,drop,nasa in SPECS:
    C,st=load(study,pref)
    print('\n###',study,label)
    notused=[c for c in C.columns if c not in st.index]
    print('samples in counts but not in NASA SampleTable (not used by NASA):',notused)
    cond=st.astype(str)
    A=[s for s in st.index if re.search(ra,cond[s]) and s in C.columns]
    B=[s for s in st.index if re.search(rb,cond[s]) and s in C.columns]
    print('n flight-like',len(A),'n ground-like',len(B),'; flagged samples inside these groups:',[d for d in drop if d in A+B])
    allr,na,nb,dfa=fit(C,cond,A,B)
    wo,na2,nb2,dfw=fit(C,cond,A,B,drop=drop)
    print('residual df all/without:',dfa,dfw)
    j=allr.join(wo,lsuffix='_all',rsuffix='_wo',how='inner')
    sa=j.q_all<0.05; sw=j.q_wo<0.05
    lost=(sa&~sw).sum(); gained=(~sa&sw).sum(); both=(sa&sw).sum()
    flip=(sa&sw&(np.sign(j.lfc_all)!=np.sign(j.lfc_wo))).sum()
    # NASA table significant genes
    ns=None; ov=None
    if nasa:
        col='Adj.p.value_'+nasa
        D=pd.read_csv(f'{ROOT}/data/{study}/{pref}_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL',col]).set_index('ENSEMBL')[col]
        D.index=[str(i).split('.')[0] for i in D.index]
        ns=set(D.index[D<0.05])
        ov=len(ns & set(j.index[sa]))
    r=dict(study=study,contrast=label,n_flight=len(A),n_ground=len(B),n_dropped=len([d for d in drop if d in A+B]),genes_tested=len(j),sig_all=int(sa.sum()),sig_without=int(sw.sum()),lost=int(lost),gained=int(gained),both=int(both),direction_flips=int(flip),nasa_sig=None if ns is None else len(ns),nasa_overlap_with_my_all=ov)
    print(r); rows.append(r)
    j.to_csv(X+f'de_{study}_{re.sub("[^A-Za-z0-9]+","_",label)[:30]}.csv.gz')
pd.DataFrame(rows).to_csv(X+'de_effect_summary.csv',index=False)
print(pd.DataFrame(rows).to_string())
