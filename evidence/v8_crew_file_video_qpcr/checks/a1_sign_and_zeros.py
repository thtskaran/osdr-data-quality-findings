# For every sheet: parse stated comparison, recompute direction from counts, compare with both DE log2FC columns;
# also zero statistics.
import sys, re, numpy as np, pandas as pd
from scipy.stats import spearmanr
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
sheets=['I4-FP1','I4-FP2','I4-FP3','I4-RP1','I4-RP2','I4-RP4','I4-RP5','I4-RP6','I4-LP1','I4-LP2','I4-LP4','I4-LP5','I4-LP6']
def parse_group(s):
    return [x.strip() for x in s.strip().strip('()').split(',')]
out=[]
for sh in sheets:
    import csv
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    comp=raw.iloc[3,1]; note=raw.iloc[5,1]
    m=re.match(r'\((.*?)\)\s*vs\s*\((.*?)\)',comp); A=parse_group(m.group(1)); B=parse_group(m.group(2))
    src=raw.iloc[6].tolist(); crew=raw.iloc[7].tolist(); tp=raw.iloc[8].tolist()
    hdr_end=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]
    d=raw.iloc[hdr_end+1:].copy(); d.index=d[0]; 
    cols=range(1,raw.shape[1])
    fc=[j for j in cols if src[j]=='featureCounts']; sa=[j for j in cols if src[j]=='salmon']
    res_cols=[j for j in cols if src[j] not in('featureCounts','salmon')]
    lab=tp
    def num(js): return d[js].replace({'NA':np.nan,'':np.nan}).astype(float)
    C=num(fc); S=num(sa); R=num(res_cols); R.columns=['d_lfc','d_p','d_padj','s_lfc','s_p','s_padj']
    Aidx=[j for j in fc if lab[j] in A]; Bidx=[j for j in fc if lab[j] in B]
    # sanity: every fc column is in A or B
    assert len(Aidx)+len(Bidx)==len(fc),(sh,len(Aidx),len(Bidx),len(fc))
    cpm=C/C.sum()*1e6
    # DESeq2-style median-of-ratios size factors (genes with all counts >0)
    ok=(C>0).all(axis=1); lg=np.log(C[ok]); sf=np.exp((lg.sub(lg.mean(axis=1),axis=0)).median())
    norm=C/sf.values
    ma=norm[Aidx].mean(axis=1); mb=norm[Bidx].mean(axis=1)
    well=(C.mean(axis=1)>=20)&(ma>=5)&(mb>=5)
    lfc_AoverB=np.log2(ma/mb)
    cc=pd.DataFrame({'mine':lfc_AoverB,'d':R.d_lfc,'s':R.s_lfc,'dp':R.d_padj,'sp':R.s_padj})[well]
    rd=spearmanr(cc.mine,cc.d,nan_policy='omit')[0]; rs=spearmanr(cc.mine,cc.s,nan_policy='omit')[0]
    # DESeq2 includes shrinkage? compare slopes
    both=cc.dropna(subset=['d'])
    sl=np.polyfit(both.mine,both.d,1)[0]
    # sign agreement among strong genes
    strong=both[(both.mine.abs()>1)]
    agree=(np.sign(strong.mine)==np.sign(strong.d)).mean() if len(strong) else np.nan
    # zeros: among genes with a DESeq2 result
    dall=R.d_lfc; sall=R.s_lfc
    n=len(R); nd=dall.notna().sum(); nz=(dall==0).sum(); nza=(dall.abs()<1e-12).sum()
    ns=sall.notna().sum(); nsz=(sall==0).sum()
    padj_na=R.d_padj.isna().sum()
    zero_genes_padj=R.d_padj[dall==0]
    out.append(dict(sheet=sh,comparison=comp,A=';'.join(A),B=';'.join(B),nA=len(Aidx),nB=len(Bidx),genes=n,well=int(well.sum()),
        spearman_mine_vs_deseq2=round(rd,3),spearman_mine_vs_pipeline=round(rs,3),slope_deseq2_on_mine=round(sl,3),
        strong_genes=len(strong),strong_sign_agree_deseq2=round(agree,3),
        deseq2_nonNA=nd,deseq2_zero=nz,frac_zero_of_nonNA=round(nz/nd,4),frac_zero_of_all=round(nz/n,4),
        pipe_nonNA=ns,pipe_zero=nsz,
        zero_padj_NA=int(zero_genes_padj.isna().sum()),zero_padj_notNA=int(zero_genes_padj.notna().sum()),
        deseq2_padj_nonNA=int(R.d_padj.notna().sum()),deseq2_p_nonNA=int(R.d_p.notna().sum()),
        n_deseq2_padj_lt05=int((R.d_padj<0.05).sum()),
        ))
    if sh in('I4-FP1','I4-RP1','I4-RP2','I4-RP4'):
        # save well genes' table for follow-up
        cc.to_csv(f'<project>/external/verification/v8_crew_file_video_qpcr/well_{sh}.csv')
df=pd.DataFrame(out); pd.set_option('display.width',250,'display.max_columns',40,'display.max_colwidth',60)
print(df.T.to_string())
df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/a1_sign_and_zeros.csv',index=False)
