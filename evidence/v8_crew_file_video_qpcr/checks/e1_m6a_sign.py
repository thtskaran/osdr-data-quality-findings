# NEW check (outside the brief): direction of the methylKit methylation difference in the m6A file, sheet by sheet,
# compared with the m6Anet probabilities in the same rows. Group A = first-named group in the Comparison line.
import csv, re, numpy as np, pandas as pd
from scipy.stats import spearmanr
T='<project>/external/verification/v8_crew_file_video_qpcr/m6a_tsv/'
grp=lambda s:[x.strip() for x in s.strip().strip('()').split(',')]
import sys
for sh in sys.argv[1].split(','):
    rows=list(csv.reader(open(T+sh+'.tsv'),delimiter='\t')); W=max(len(r) for r in rows)
    raw=pd.DataFrame([r+['']*(W-len(r)) for r in rows],dtype=str)
    comp=raw.iloc[3,1]; m=re.match(r'\((.*?)\)\s*vs\s*\((.*?)\)',comp); A=grp(m.group(1)); B=grp(m.group(2))
    # header rows: find the one with timepoints (row index of 'ENSEMBL' second header)
    h=[i for i in range(6,16) if raw.iloc[i,0]=='ENSEMBL'][0]
    tp=raw.iloc[h].tolist(); d=raw.iloc[h+1:]
    pc=[j for j in range(4,W-3)]
    P=d[pc].replace({'NA':np.nan,'':np.nan}).astype(float); P.columns=[tp[j] for j in pc]
    ia=[c for c in P.columns if c in A]; ib=[c for c in P.columns if c in B]
    # columns with duplicate labels: pick by position
    cols=list(range(P.shape[1])); A_idx=[k for k,c in enumerate(P.columns) if c in A]; B_idx=[k for k,c in enumerate(P.columns) if c in B]
    Pa=P.iloc[:,A_idx]; Pb=P.iloc[:,B_idx]
    ok=(Pa.notna().sum(axis=1)>=2)&(Pb.notna().sum(axis=1)>=2)
    mine=(Pa.mean(axis=1)-Pb.mean(axis=1))[ok]*100
    diff=d[W-1].replace({'NA':np.nan}).astype(float)[ok]; q=d[W-2].replace({'NA':np.nan}).astype(float)[ok]
    ok2=diff.notna()
    print(sh,comp,'rows with >=2 values per group:',int(ok.sum()),' Spearman(mine A-B prob diff in percent points, methylKit diff) = %.3f'%spearmanr(mine[ok2],diff[ok2])[0],
          '; sign agreement (|mine|>5): %.3f of %d'%((np.sign(mine[ok2][mine[ok2].abs()>5])==np.sign(diff[ok2][mine[ok2].abs()>5])).mean(),int((mine[ok2].abs()>5).sum())),
          '; q<0.01 rows:',int((q<0.01).sum()))
