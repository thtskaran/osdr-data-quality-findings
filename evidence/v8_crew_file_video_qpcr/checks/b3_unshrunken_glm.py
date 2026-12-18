# Independent NB-GLM (counts ~ crew + group, offset = log size factor) for well-expressed genes: unshrunken log2FC and Wald p,
# compared with sheet's DESeq2 log2FC / p and edgeR log2FC. Group A vs B as stated in the sheet's Comparison line.
import csv, re, sys, numpy as np, pandas as pd, warnings
import statsmodels.api as sm
from scipy.stats import spearmanr
warnings.filterwarnings('ignore')
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
grp=lambda s:[x.strip() for x in s.strip().strip('()').split(',')]
res=[]
for sh in ['I4-FP1','I4-FP2','I4-LP4','I4-RP1','I4-RP2','I4-RP4']:
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    comp=raw.iloc[3,1]; m=re.match(r'\((.*?)\)\s*vs\s*\((.*?)\)',comp); A=grp(m.group(1)); B=grp(m.group(2))
    src=raw.iloc[6].tolist(); crew=raw.iloc[7].tolist(); tp=raw.iloc[8].tolist()
    h=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]; d=raw.iloc[h+1:]
    fc=[j for j in range(1,W) if src[j]=='featureCounts']
    C=d[fc].astype(float).values
    ok=(C>0).all(axis=1); lg=np.log(C[ok]); sf=np.exp(np.median(lg-lg.mean(axis=1,keepdims=True),axis=0))
    g=np.array([1.0 if tp[j] in A else 0.0 for j in fc])
    cr=[crew[j] for j in fc]; uc=sorted(set(cr))[1:]
    X=np.column_stack([np.ones(len(fc))]+[[1.0 if c==u else 0.0 for c in cr] for u in uc]+[g])
    Rr=d[[W-6,W-5,W-3]].replace({'NA':np.nan}).astype(float).values
    sel=np.where(C.mean(axis=1)>=10)[0]
    if len(sel)>3000: sel=sel[np.argsort(-C[sel].mean(axis=1))[:3000]]
    out=[]
    for i in sel:
        y=C[i]
        try:
            mu=sm.GLM(y,X,family=sm.families.Poisson(),offset=np.log(sf)).fit().mu
            a=max(np.sum(((y-mu)**2-mu)/mu**2)/(len(y)-X.shape[1]),1e-2)
            f=sm.GLM(y,X,family=sm.families.NegativeBinomial(alpha=a),offset=np.log(sf)).fit()
            out.append((i,f.params[-1]/np.log(2),f.bse[-1]/np.log(2),f.pvalues[-1]))
        except Exception as e: pass
    o=pd.DataFrame(out,columns=['i','lfc','se','p']).set_index('i')
    o['sheet_dlfc']=Rr[o.index,0]; o['sheet_dp']=Rr[o.index,1]; o['sheet_elfc']=Rr[o.index,2]
    k=o.dropna()
    r=dict(sheet=sh,comparison=comp,n_genes=len(k),
      rho_my_lfc_vs_sheet_edgeR=round(spearmanr(k.lfc,k.sheet_elfc)[0],3),
      rho_my_lfc_vs_sheet_DESeq2=round(spearmanr(k.lfc,k.sheet_dlfc)[0],3),
      rho_my_p_vs_sheet_DESeq2_p=round(spearmanr(k.p,k.sheet_dp)[0],3),
      median_abs_my_lfc=round(float(k.lfc.abs().median()),3),median_abs_sheet_DESeq2_lfc=round(float(k.sheet_dlfc.abs().median()),4),
      frac_sheet_lfc_zero_in_these_genes=round(float((k.sheet_dlfc==0).mean()),3),
      n_myP_lt_0_01=int((k.p<0.01).sum()),n_myP_lt_0_01_sheet_zero=int(((k.p<0.01)&(k.sheet_dlfc==0)).sum()),
      my_unshrunk_abs_lfc_where_sheet_zero_median=round(float(k.lfc[k.sheet_dlfc==0].abs().median()),3))
    res.append(r); print(r,flush=True)
pd.DataFrame(res).to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/b3_unshrunken_glm.csv',index=False)
