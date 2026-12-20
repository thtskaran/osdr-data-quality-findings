"""N58: do NASA's published Log2fc columns follow the group means of NASA's own normalised counts (ext2 groups = the paper's n)?"""
import pandas as pd, numpy as np
from scipy import stats
def chk(de, nc, sc, pairs, label, ncolsep=None):
    H = pd.read_csv(de, nrows=0).columns
    N = pd.read_csv(nc, index_col=0); L = np.log2(N + 1)
    st = pd.read_csv(sc, index_col=0)['condition'].astype(str)
    print('\n##', label)
    for A, B, key in pairs:
        col = [c for c in H if c.startswith('Log2fc_') and c.endswith(key)]
        if not col: print('   no column for', key); continue
        d = pd.read_csv(de, usecols=['ENSEMBL'] + col, index_col=0, low_memory=False)[col[0]]
        ia = list(st.index[st == A]); ib = list(st.index[st == B])
        gi = d.index.intersection(L.index)
        diff = L.loc[gi, ia].mean(axis=1) - L.loc[gi, ib].mean(axis=1)
        r = stats.spearmanr(diff.values, d.loc[gi].values, nan_policy='omit')[0]
        print(f'   {col[0][7:]:130s} n={len(ia)}v{len(ib)}  Spearman(NASA log2fc, mean diff A-B) = {r:.3f}')
I = 'Euthasol.IP...Not.Applicable...Liquid.Nitrogen...Upon.euthanasia...0.day'
g = lambda t, c: f'Euthasol.IP...{t}...Liquid.Nitrogen...Carcass...0.day'
pairs = []
for lab, nm in [('Dry Ice', 'Dry.Ice'), ('Liquid Nitrogen', 'Liquid.Nitrogen'), ('RNALater', 'RNALater')]:
    A = g(None, None).replace('Euthasol.IP...None', f'Euthasol.IP...{nm}')
    pairs.append((A, I, f'({lab} & Liquid Nitrogen & Carcass & 0 day)v(Euthasol IP & Not Applicable & Liquid Nitrogen & Upon euthanasia & 0 day)'.replace(f'({lab}', f'(Euthasol IP & {lab}')))
chk('data/OSD-235/GLDS-235_rna_seq_differential_expression_GLbulkRNAseq.csv', 'data/OSD-235/GLDS-235_rna_seq_Normalized_Counts_GLbulkRNAseq.csv', 'data/OSD-235/GLDS-235_rna_seq_SampleTable_GLbulkRNAseq.csv', pairs, 'OSD-235 liver (ext2-equivalent groups)')
pairs = [(f'Euth_C_{x}_ext2', 'Euth_I_LN2', f'(Euth_C_{x}_ext2)v(Euth_I_LN2)') for x in ('DI', 'LN2', 'RNAlat')]
chk('data/OSD-236/GLDS-236_rna_seq_differential_expression.csv', 'data/OSD-236/GLDS-236_rna_seq_Normalized_Counts.csv', 'data/OSD-236/GLDS-236_rna_seq_SampleTable.csv', pairs, 'OSD-236 quadriceps standard table')
