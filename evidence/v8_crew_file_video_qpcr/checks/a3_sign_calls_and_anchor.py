# Per-sheet direction call using raw featureCounts counts (size-factor normalised, median of ratios),
# compared with the pipeline (edgeR) and DESeq2 columns; plus a haemoglobin-gene anchor (paper: erythroid genes up at R+1).
import csv, re, numpy as np, pandas as pd
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
sheets=['I4-FP1','I4-FP2','I4-FP3','I4-LP1','I4-LP2','I4-LP4','I4-LP5','I4-LP6','I4-RP1','I4-RP2','I4-RP4','I4-RP5','I4-RP6']
grp=lambda s:[x.strip() for x in s.strip().strip('()').split(',')]
rows_out=[]
hb={}  # gene name unknown in file (Ensembl IDs only); use known Ensembl gene IDs (versionless)
HB={'ENSG00000206172':'HBA1','ENSG00000188536':'HBA2','ENSG00000244734':'HBB','ENSG00000223609':'HBD','ENSG00000213934':'HBG1','ENSG00000158578':'ALAS2','ENSG00000004939':'SLC4A1','ENSG00000169877':'AHSP'}
anch=[]
for sh in sheets:
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    comp=raw.iloc[3,1]; m=re.match(r'\((.*?)\)\s*vs\s*\((.*?)\)',comp); A=grp(m.group(1)); B=grp(m.group(2))
    src=raw.iloc[6].tolist(); tp=raw.iloc[8].tolist()
    h=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]
    d=raw.iloc[h+1:]; d.index=[x.split('.')[0] for x in d[0]]
    fc=[j for j in range(1,W) if src[j]=='featureCounts']
    C=d[fc].astype(float); ok=(C>0).all(axis=1)
    lg=np.log(C[ok]); sf=np.exp(lg.sub(lg.mean(axis=1),axis=0).median()); N=C/sf.values
    ia=[c for c,j in zip(N.columns,fc) if tp[j] in A]; ib=[c for c,j in zip(N.columns,fc) if tp[j] in B]
    ma=N[ia].mean(axis=1); mb=N[ib].mean(axis=1)
    mine=np.log2(ma/mb)
    R=d[[W-6,W-5,W-4,W-3,W-2,W-1]].replace({'NA':np.nan}).astype(float); R.columns=['d_lfc','d_p','d_padj','p_lfc','p_p','p_padj']
    well=(C.mean(axis=1)>=20)&(ma>=5)&(mb>=5)
    out={'sheet':sh,'stated_comparison':comp,'stated_positive_means':raw.iloc[5,1],'n_well_expressed':int(well.sum())}
    for thr in (0.0,0.5):
        sel=well&(mine.abs()>thr)&R.p_lfc.notna()
        out[f'edgeR_sign_agree_|mine|>{thr}']=round(float((np.sign(mine[sel])==np.sign(R.p_lfc[sel])).mean()),3)
        out[f'n_edgeR_|mine|>{thr}']=int(sel.sum())
        sel=well&(mine.abs()>thr)&(R.d_lfc!=0)&R.d_lfc.notna()
        out[f'DESeq2_sign_agree_|mine|>{thr}']=round(float((np.sign(mine[sel])==np.sign(R.d_lfc[sel])).mean()),3) if sel.sum() else np.nan
        out[f'n_DESeq2_nonzero_|mine|>{thr}']=int(sel.sum())
    # is the sign call a clean majority?
    rows_out.append(out)
    for g,n in HB.items():
        if g in mine.index and ma[g]+mb[g]>20:
            anch.append((sh,n,round(float(mine[g]),2),R.p_lfc[g],R.d_lfc[g]))
df=pd.DataFrame(rows_out); pd.set_option('display.width',300,'display.max_columns',30,'display.max_colwidth',70)
print(df.drop(columns=['stated_positive_means']).to_string()); df.to_csv('<project>/research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/a3_sign_calls.csv',index=False)
a=pd.DataFrame(anch,columns=['sheet','gene','mine_log2_AoverB','edgeR_lfc','DESeq2_lfc'])
print(a.pivot(index='gene',columns='sheet',values='mine_log2_AoverB')[['I4-FP1','I4-LP1','I4-RP1','I4-RP2','I4-RP4']].to_string())
print(a.pivot(index='gene',columns='sheet',values='edgeR_lfc')[['I4-FP1','I4-LP1','I4-RP1','I4-RP2','I4-RP4']].round(2).to_string())
