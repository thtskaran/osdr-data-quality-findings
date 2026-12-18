# Are the DESeq2 log2FC values consistent with the DESeq2 p-values in the same row?
# Wald z from p; implied SE = |lfc|/z. Compare with what the counts allow.
import csv, numpy as np, pandas as pd
from scipy.stats import norm
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
sheets=['I4-FP1','I4-FP2','I4-FP3','I4-LP1','I4-LP2','I4-LP4','I4-LP5','I4-LP6','I4-RP1','I4-RP2','I4-RP4','I4-RP5','I4-RP6']
out=[]
for sh in sheets:
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    src=raw.iloc[6].tolist(); h=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]
    d=raw.iloc[h+1:]
    fc=[j for j in range(1,W) if src[j]=='featureCounts']
    C=d[fc].astype(float); mean=C.mean(axis=1).values
    R=d[[W-6,W-5,W-4,W-3,W-2,W-1]].replace({'NA':np.nan}).astype(float); R.columns=['lfc','p','padj','plfc','pp','ppadj']
    t=R.p.notna()
    n=int(t.sum()); z0=(R.lfc[t]==0).mean()
    sig=(R.p<0.05)
    z=norm.isf(R.p/2)
    nzs=sig&(R.lfc==0)
    se=(R.lfc.abs()/z)[sig&(R.lfc!=0)&(R.p>1e-12)]
    # edgeR for same genes: share of edgeR p<0.05 genes in which DESeq2 lfc==0
    out.append(dict(sheet=sh,genes_with_p=n,frac_lfc_zero=round(z0,4),p_lt_0_05=int(sig.sum()),
        p_lt_0_05_but_lfc_exactly_0=int(nzs.sum()),padj_lt_0_05=int((R.padj<0.05).sum()),
        padj_lt_0_05_but_lfc_exactly_0=int(((R.padj<0.05)&(R.lfc==0)).sum()),
        max_abs_lfc=round(float(R.lfc.abs().max()),3),median_abs_lfc_p_lt_0_05=round(float(R.lfc[sig].abs().median()),4),
        median_implied_SE_nonzero=round(float(se.median()),5) if len(se) else np.nan,
        edgeR_max_abs_lfc=round(float(R.plfc.abs().max()),2),edgeR_frac_zero=round(float((R.plfc[R.plfc.notna()]==0).mean()),4)))
df=pd.DataFrame(out); pd.set_option('display.width',300,'display.max_columns',30)
print(df.to_string()); df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/b2_shrinkage_vs_pvalue.csv',index=False)
