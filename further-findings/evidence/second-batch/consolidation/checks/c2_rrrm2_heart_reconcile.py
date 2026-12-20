# Consolidation check 2b: why do y3 (N57) and x5 (S5) differ on ISS-T vs live-return ground controls in OSD-580 heart?
# One tissue, no new DESeq2 run: (1) count x5's stored DESeq2 results at padj<0.05; (2) repeat y3's Welch+BH on the same samples,
# on y3's gene filter (median>0 over all 78 columns) and on x5's gene filter (>=10 counts in >=3 of the 10 samples); (3) Welch p<0.001 counts.
import pandas as pd, numpy as np, re
from scipy import stats
def bh(p):
    p=np.asarray(p); n=len(p); o=np.argsort(p); r=np.empty(n); r[o]=p[o]*n/np.arange(1,n+1)
    r2=np.minimum.accumulate(r[o][::-1])[::-1]; out=np.empty(n); out[o]=np.minimum(r2,1); return out
b="data/OSD-580/"
N=pd.read_csv(b+"GLDS-573_rna_seq_Normalized_Counts.csv",index_col=0)
C=pd.read_csv(b+"GLDS-573_rna_seq_RSEM_Unnormalized_Counts.csv",index_col=0)
print("normalised table",N.shape,"raw table",C.shape,"same columns:",list(N.columns)==list(C.columns))
x5="second-batch/x5/checks/"
for age in ("YNG","OLD"):
    a=[c for c in N.columns if re.search(rf"_GC_ISS-T_{age}_",c)]; l=[c for c in N.columns if re.search(rf"_GC_LAR_{age}_",c)]
    print(f"\n== {age}: ISS-T GC n={len(a)}, LAR GC n={len(l)}")
    d=pd.read_csv(x5+f"s5_heart_{age}_GC_ISST_vs_LAR.csv",index_col=0)
    print(f"  x5 stored DESeq2 table: genes tested {len(d)}, padj<0.05: {(d.padj<0.05).sum()}, padj<0.01: {(d.padj<0.01).sum()}")
    for lab,keep in (("y3 filter (median>0, all 78 cols)",N.median(axis=1)>0),
                     ("x5 filter (>=10 raw counts in >=3 of these 10)",(C[a+l]>=10).sum(axis=1)>=3)):
        L=np.log2(N[keep]+1)
        t,p=stats.ttest_ind(L[a].values,L[l].values,axis=1,equal_var=False); p=np.nan_to_num(p,nan=1.0)
        print(f"  Welch on log2(NASA normalised+1), {lab}: genes {keep.sum()}, BH<0.05 {(bh(p)<0.05).sum()}, p<0.001 {(p<0.001).sum()}, p<0.01 {(p<0.01).sum()}")
