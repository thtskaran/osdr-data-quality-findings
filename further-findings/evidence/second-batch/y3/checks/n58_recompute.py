"""N58: do NASA's DE tables of OSD-235/236 follow from NASA's own normalised counts for the groups of the paper's Tables 2 and 3?
Welch t + BH on log2(norm+1), same groups; plus Spearman of NASA's Log2fc with the recomputed difference of group means."""
import pandas as pd, numpy as np, re
from scipy import stats
def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p); r = np.empty(n); r[o] = p[o]*n/np.arange(1, n+1)
    r2 = np.minimum.accumulate(r[o][::-1])[::-1]; out = np.empty(n); out[o] = np.minimum(r2, 1); return out
def go(N, st, A, B, de, label):
    ia = list(st.index[st == A]); ib = list(st.index[st == B])
    L = np.log2(N + 1); L = L[(N.median(axis=1) > 0)]
    t, p = stats.ttest_ind(L[ia].values, L[ib].values, axis=1, equal_var=False); p = np.nan_to_num(p, nan=1.0)
    f = bh(p); d = L[ib].mean(axis=1) - L[ia].mean(axis=1)
    key = f'({A.replace(".", " ")})v({B.replace(".", " ")})'
    return len(ia), len(ib), int((f < 0.05).sum()), int(((f < 0.05) & (d.abs() > 1.5)).sum())
# liver 235
N = pd.read_csv('data/OSD-235/GLDS-235_rna_seq_Normalized_Counts_GLbulkRNAseq.csv', index_col=0)
st = pd.read_csv('data/OSD-235/GLDS-235_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)['condition']
I = 'Euthasol.IP...Not.Applicable...Liquid.Nitrogen...Upon.euthanasia...0.day'
print('OSD-235 liver (paper Table 2: 3798 / 784 / 2118 ; NASA DESeq2 table: 6619 / 4397 / 2255)')
for nm, g in [('Euth_C_DI', 'Euthasol.IP...Dry.Ice...Liquid.Nitrogen...Carcass...0.day'), ('Euth_C_LN2', 'Euthasol.IP...Liquid.Nitrogen...Liquid.Nitrogen...Carcass...0.day'), ('Euth_C_RL', 'Euthasol.IP...RNALater...Liquid.Nitrogen...Carcass...0.day')]:
    r = go(N, st, g, I, None, nm); print(f'  {nm} v Euth_I_LN2: n={r[0]} v {r[1]}  Welch+BH FDR<0.05: {r[2]}  (and |log2FC|>1.5: {r[3]})')
# quadriceps 236
for fn, lab, paper in [('GLDS-236_rna_seq_Normalized_Counts.csv', 'standard-normalised', '2 / 36 / 2'), ('GLDS-236_rna_seq_ERCC_Normalized_Counts.csv', 'ERCC-normalised', '2 / 36 / 2')]:
    N = pd.read_csv('data/OSD-236/' + fn, index_col=0)
    st = pd.read_csv('data/OSD-236/GLDS-236_rna_seq_SampleTable.csv', index_col=0)['condition']
    print(f'OSD-236 quadriceps {lab} (paper Table 3: {paper}); group sizes:', dict(st.value_counts()))
    for ext in ('ext1', 'ext2'):
        for nm in ('Euth_C_DI', 'Euth_C_LN2', 'Euth_C_RNAlat'):
            r = go(N, st, f'{nm}_{ext}', 'Euth_I_LN2', None, nm)
            print(f'  {nm}_{ext} v Euth_I_LN2: n={r[0]} v {r[1]}  Welch+BH FDR<0.05: {r[2]}  (|log2FC|>1.5: {r[3]})')
