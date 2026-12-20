# Tissue-content check. Pre-stated (before running):
# Panels of tissue-specific mouse genes (below). Per sample: fraction of total DESeq2-normalised counts in each panel.
# Own-tissue panel(s) per study declared; all other panels = foreign.
# Flag a sample for panel P if robust z of log10(frac+1e-6) within study (median/MAD*1.4826) > 4 AND frac > 0.001.
# Sanity: total foreign fraction > 0.05 is reported as 'does not look like tissue'.
# Validation: (1) top non-ambiguous panel equals own tissue in control studies (liver OSD-242, muscle OSD-99, cerebellum OSD-525);
# (2) in-silico spike: add 5% (of total) of liver counts from a liver sample to a mammary sample; must be flagged; unspiked not.
import sys,csv,math,statistics as st,glob
import numpy as np, pandas as pd
P={
'liver':'Alb Apoa1 Apoa2 Apoc3 Apoh Fgb Fga Fgg Ahsg Serpina1a Serpina1b Serpina1c Cyp2e1 Hp Mup3'.split(),
'muscle':'Acta1 Ckm Myh4 Myh1 Myh2 Tnnt3 Tnni2 Mylpf Myl1 Atp2a1'.split(),
'pancreas':'Prss2 Cpa1 Cpa2 Ctrb1 Cela1 Cela2a Cela3b Pnlip Try4 Pnliprp1 Cel'.split(),
'brain':'Plp1 Mbp Mobp Mog Snap25 Syt1 Stmn2 Gad1 Slc17a7'.split(),
'heart':'Myh6 Nppa Nppb Myl7 Myl4 Actc1 Tnnt2 Myl2 Myl3'.split(),
'kidney':'Umod Slc34a1 Kap Lrp2 Slc12a1 Nphs1 Nphs2 Slc22a6'.split(),
'lung':'Sftpc Sftpb Sftpa1 Sftpd Scgb1a1 Ager'.split(),
'intestine':'Vil1 Cdx2 Fabp2 Apoa4 Reg3g Lct'.split(),
'skin':'Krt1 Krt10 Lor Flg Krt2'.split(),
'mammary_epi':'Csn2 Csn3 Csn1s1 Wap Lalba Krt18 Krt8 Elf5 Krt5 Krt14 Krt19 Glycam1'.split(),
'adipose':'Adipoq Lep Plin1 Fabp4 Cfd Retn Cidea Lipe'.split(),
'cerebellum':'Pcp2 Cbln1 Gabra6 Calb1 Car8 Itpr1 Neurod1'.split(),
}
def load(n):
    d=f'data/OSD-{n}/'
    nc=glob.glob(d+'*_Normalized_Counts_GLbulkRNAseq.csv')[0]
    de=glob.glob(d+'*_differential_expression_GLbulkRNAseq.csv')[0]
    sym=pd.read_csv(de,usecols=[0,1],index_col=0).iloc[:,0]
    X=pd.read_csv(nc,index_col=0)
    X.index=[sym.get(i,i) for i in X.index]
    X=X[~X.index.duplicated(keep='first')]
    return X
def fracs(X):
    tot=X.sum(0)
    out={}
    for k,g in P.items():
        g=[x for x in g if x in X.index]
        out[k]=X.loc[g].sum(0)/tot
    return pd.DataFrame(out)
def robust_flags(F,own):
    res=[]
    for k in F.columns:
        if k in own: continue
        l=np.log10(F[k]+1e-6); m=l.median(); mad=1.4826*(l-m).abs().median()
        mad=max(mad,0.05)
        z=(l-m)/mad
        for s in F.index:
            if z[s]>4 and F.loc[s,k]>0.001: res.append((s,k,round(F.loc[s,k],5),round(z[s],1)))
    return res
if __name__=='__main__':
    n,own=sys.argv[1],sys.argv[2].split(',')
    X=load(n); F=fracs(X)
    F['foreign_total']=F[[c for c in P if c not in own]].sum(1)
    F.to_csv(f'blind-check/answers/non-plant-3/checks/tissue_fracs_OSD{n}.csv')
    pd.set_option('display.width',250); pd.set_option('display.max_rows',200)
    print(n,'genes',X.shape, 'panel genes found:',{k:sum(g in X.index for g in v) for k,v in P.items()})
    print(F.round(4))
    print('own-panel top?', (F[[c for c in P]].idxmax(1)).value_counts().to_dict())
    print('FLAGS',robust_flags(F.drop(columns='foreign_total'),own))
    print('foreign_total >0.05:',list(F.index[F.foreign_total>0.05]))
    if len(sys.argv)>3 and sys.argv[3]=='spike':
        liv=load(242); fl=liv.iloc[:,0]
        fl=fl/fl.sum()
        s0=X.columns[0]; Y=X.copy()
        for frac in (0.01,0.05):
            Y=X.copy(); add=(fl.reindex(Y.index).fillna(0)*Y[s0].sum()*frac/(1-frac))
            Y[s0]=Y[s0]+add
            F2=fracs(Y); print('SPIKE',frac,'liver frac in',s0,round(F2.loc[s0,'liver'],4),'flags:',[f for f in robust_flags(F2,own) if f[0]==s0],'other-sample flags:',[f for f in robust_flags(F2,own) if f[0]!=s0])
