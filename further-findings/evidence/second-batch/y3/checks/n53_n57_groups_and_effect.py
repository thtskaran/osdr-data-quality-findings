"""N53 / N57: what grouping did NASA's processed differential-expression tables use, and does the euthanasia-location
mislabel change them?  Reads only NASA's processed files under data/OSD-<n>/.
python3 n53_n57_groups_and_effect.py   (writes to stdout)"""
import pandas as pd, numpy as np, re, itertools
from scipy import stats
rng = np.random.default_rng(1)
D = 'data/OSD-%d/'
STUD = {561:('GLDS-556','Normalized_Counts_GLbulkRNAseq','DE_GLbulkRNAseq'),
        562:('GLDS-557','Normalized_Counts_GLbulkRNAseq','DE_GLbulkRNAseq'),
        580:('GLDS-573','Normalized_Counts','DE_GLbulkRNAseq'),
        771:('GLDS-674','Normalized_Counts_GLbulkRNAseq','DE_GLbulkRNAseq')}
def san(s):  # NASA's group-name sanitising
    return re.sub(r'[^A-Za-z0-9]', '.', s)
def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p); r = np.empty(n); r[o] = p[o]*n/np.arange(1, n+1)
    r2 = np.minimum.accumulate(r[o][::-1])[::-1]; out = np.empty(n); out[o] = np.minimum(r2, 1); return out
def cohort(n):  # ISS-T / LAR from the sample name
    return 'ISS-T' if '_ISS-T_' in n else ('LAR' if '_LAR_' in n else '?')
def tt(L, a, b):
    """Welch t on log2(norm+1) between column sets a and b; returns t, p, fdr"""
    A = L[a].values; B = L[b].values
    t, p = stats.ttest_ind(A, B, axis=1, equal_var=False)
    p = np.nan_to_num(p, nan=1.0); t = np.nan_to_num(t)
    return t, p, bh(p)
for osd, (g, ncf, _) in STUD.items():
    print('\n' + '='*100 + f'\nOSD-{osd}')
    st = pd.read_csv(D % osd + f'{g}_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)['condition']
    rs = glob = None
    import glob as G
    rs = pd.read_csv(G.glob(D % osd + f'{g}_rna_seq_bulkRNASeq_v*_runsheet.csv')[0]).set_index('Sample Name')
    # --- 1. membership of each processed group
    print('Groups actually used by NASA (SampleTable condition) and their cohorts (from sample names):')
    tab = pd.DataFrame({'cond': st, 'cohort': [cohort(i) for i in st.index],
                        'agename': ['OLD' if '_OLD_' in i else 'YNG' for i in st.index],
                        'agefactor': rs.loc[st.index, 'Factor Value[Age]'].values})
    for c, sub in tab.groupby('cond'):
        print(f'  {c:55s} n={len(sub):2d}  ISS-T={sum(sub.cohort=="ISS-T")} LAR={sum(sub.cohort=="LAR")}  '
              f'name-age OLD={sum(sub.agename=="OLD")} YNG={sum(sub.agename=="YNG")}')
    tab.to_csv(f'second-batch/y3/checks/n57_groups_OSD-{osd}.csv')
    # --- 2. does the DE table follow those groups?  recompute log2FC from the normalised counts
    N = pd.read_csv(D % osd + f'{g}_rna_seq_{ncf}.csv', index_col=0)
    DEh = pd.read_csv(D % osd + f'{g}_rna_seq_differential_expression_GLbulkRNAseq.csv', index_col=0)
    L = np.log2(N + 1)
    cs = [c for c in DEh.columns if c.startswith('Log2fc_')]
    print(f'DE table: {DEh.shape[0]} genes, {len(cs)} contrasts; genes in normalised table {N.shape[0]}')
    res = []
    for c in cs[:]:
        m = re.match(r'Log2fc_\((.*)\)v\((.*)\)$', c)
        A, B = m.group(1), m.group(2)
        ia = st.index[st == san(A)]; ib = st.index[st == san(B)]
        if len(ia) == 0 or len(ib) == 0: res.append((A, B, len(ia), len(ib), np.nan, np.nan)); continue
        # NASA's DE table is restricted to genes in DEh.index; same index?
        gi = DEh.index.intersection(L.index)
        d = L.loc[gi, ib].mean(axis=1) - L.loc[gi, ia].mean(axis=1)
        r = stats.spearmanr(d.values, DEh.loc[gi, c].values, nan_policy='omit')[0]
        # negative control: random groups of the same sizes
        perm = rng.permutation(st.index); pa, pb = perm[:len(ia)], perm[len(ia):len(ia)+len(ib)]
        d0 = L.loc[gi, pb].mean(axis=1) - L.loc[gi, pa].mean(axis=1)
        r0 = stats.spearmanr(d0.values, DEh.loc[gi, c].values, nan_policy='omit')[0]
        res.append((A, B, len(ia), len(ib), r, r0))
    R = pd.DataFrame(res, columns=['A', 'B', 'nA', 'nB', 'rho_recorded_groups', 'rho_random_groups'])
    pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 60)
    print(R.to_string(index=False, float_format=lambda x: f'{x:.3f}'))
    R.to_csv(f'second-batch/y3/checks/n53_logfc_vs_groups_OSD-{osd}.csv', index=False)
