# (1) Are the count columns identical for the same crew/time-point label across sheets?
# (2) Do library totals per labelled column match ISA read depth (independent metadata)?
# (3) Cross-sheet consistency of log2FC columns (FP1 R+1/L vs RP sheets).
import csv, numpy as np, pandas as pd
from scipy.stats import spearmanr
T='<project>/external/verification/v8_crew_file_video_qpcr/tsv/'
def load(sh):
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    src=raw.iloc[6].tolist(); crew=raw.iloc[7].tolist(); tp=raw.iloc[8].tolist()
    h=[i for i in range(6,14) if raw.iloc[i,0]=='ENSEMBL'][0]
    d=raw.iloc[h+1:]; d.index=d[0]
    cols={}
    for j in range(1,W-6):
        cols[(src[j],crew[j],tp[j])]=pd.to_numeric(d[j].replace({'NA':np.nan,'':np.nan}))
    C=pd.DataFrame(cols)
    R=d[[W-6,W-5,W-4,W-3,W-2,W-1]].replace({'NA':np.nan}).astype(float); R.columns=['d_lfc','d_p','d_padj','p_lfc','p_p','p_padj']
    return C,R
sheets=['I4-FP1','I4-FP2','I4-FP3','I4-RP1','I4-RP2','I4-RP4','I4-RP5','I4-RP6','I4-LP1','I4-LP2','I4-LP4','I4-LP5','I4-LP6']
D={s:load(s) for s in sheets}
# (1)
ref={}
mism=[]; checked=0
for s in sheets:
    C=D[s][0]
    for col in C.columns:
        if col in ref:
            checked+=1
            a=ref[col]; b=C[col]
            if not (a.fillna(-1).equals(b.fillna(-1))): mism.append((s,col))
        else: ref[col]=C[col]
print('(1) columns compared across sheets:',checked,' mismatching:',len(mism))
print('    mismatching by source:',pd.Series([m[1][0] for m in mism]).value_counts().to_dict(),' featureCounts mismatches:',[m for m in mism if m[1][0]=='featureCounts'][:5])
print('    distinct (source,crew,timepoint) columns:',len(ref))
# (2) ISA read depth
isa=list(csv.reader(open('<project>/data/OSD-569/OSD-569_metadata_OSD-569-ISA/a_OSD-569_transcription-profiling_long-read-rna-sequencing_Oxford Nanopore Technologies.txt'),delimiter='\t'))
rd={r[0]:float(r[20]) for r in isa[1:] if r[20]}
tot=[]
for (src,crew,tp),v in ref.items():
    if src!='featureCounts': continue
    name=f'{crew}_whole-blood_{tp}'
    tot.append((name,v.sum(),rd.get(name)))
t=pd.DataFrame(tot,columns=['sample','featureCounts_total','ISA_read_depth'])
t['ratio']=t.featureCounts_total/t.ISA_read_depth
t=t.dropna()
print(t.to_string())
print('(2) Spearman totals vs ISA depth: %.3f ; Pearson on log: %.3f'%(spearmanr(t.featureCounts_total,t.ISA_read_depth)[0],np.corrcoef(np.log(t.featureCounts_total),np.log(t.ISA_read_depth))[0,1]))
# permutation baseline: within-crew label shuffles
# (3) cross-sheet log2FC consistency
def cor(a,b,col):
    x=D[a][1][col]; y=D[b][1][col]; m=x.notna()&y.notna()&(x!=0)&(y!=0)
    return spearmanr(x[m],y[m])[0],int(m.sum())
print('(3) Spearman of pipeline(edgeR) log2FC between sheets (genes with non-NA both):')
for a,b in [('I4-FP1','I4-RP1'),('I4-FP1','I4-RP2'),('I4-FP1','I4-RP4'),('I4-FP1','I4-RP5'),('I4-FP1','I4-RP6'),('I4-FP1','I4-LP1'),('I4-LP1','I4-RP1'),('I4-LP2','I4-RP2'),('I4-LP4','I4-RP4'),('I4-FP1','I4-LP2')]:
    r,n=cor(a,b,'p_lfc'); print('   ',a,'vs',b,'rho=%.3f n=%d'%(r,n))
print('    DESeq2 log2FC (nonzero in both):')
for a,b in [('I4-RP1','I4-RP2'),('I4-RP1','I4-RP4'),('I4-RP2','I4-RP4')]:
    r,n=cor(a,b,'d_lfc'); print('   ',a,'vs',b,'rho=%.3f n=%d'%(r,n))
