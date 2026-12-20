"""N53 effect of the euthanasia-location mislabel on NASA's comparisons (OSD-561, OSD-562) and
N57 cohort pooling (OSD-561, 562, 580, 771).  Uses Welch t on log2(normalised+1) from NASA's own Normalized_Counts file;
the same test is applied to recorded and corrected groupings, so the difference isolates the grouping."""
import pandas as pd, numpy as np, re
from scipy import stats
rng = np.random.default_rng(7)
D = 'data/OSD-%d/'
def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p); r = np.empty(n); r[o] = p[o]*n/np.arange(1, n+1)
    r2 = np.minimum.accumulate(r[o][::-1])[::-1]; out = np.empty(n); out[o] = np.minimum(r2, 1); return out
def welch(L, a, b):
    t, p = stats.ttest_ind(L[a].values, L[b].values, axis=1, equal_var=False)
    p = np.nan_to_num(p, nan=1.0); t = np.nan_to_num(t); return t, p, bh(p)
def load(osd, g, ncf):
    N = pd.read_csv(D % osd + f'{g}_rna_seq_{ncf}.csv', index_col=0)
    keep = N.median(axis=1) > 0   # drop genes with zero median, same for all tests
    return np.log2(N[keep] + 1)
def nde(f): return int((f < 0.05).sum())
def jacc(a, b):
    a = set(np.where(a)[0]); b = set(np.where(b)[0]); return len(a & b) / max(1, len(a | b))
def short(c): return c.replace('RRRM2_', '')
out = []
# ---------------- N53 ----------------
for osd, g, tis in [(561, 'GLDS-556', 'Cb'), (562, 'GLDS-557', 'HPC')]:
    L = load(osd, g, 'Normalized_Counts_GLbulkRNAseq'); cols = list(L.columns)
    st = pd.read_csv(D % osd + f'{g}_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)['condition']
    def S(p): return [c for c in cols if re.search(p, c)]
    gcO_all = S(r'_GC_(ISS-T|LAR)_OLD_'); fltO_iss = S(r'_FLT_ISS-T_OLD_'); fltO_lar = S(r'_FLT_LAR_OLD_')
    gcO_iss = S(r'_GC_ISS-T_OLD_'); gcO_lar = S(r'_GC_LAR_OLD_')
    fltY_iss = S(r'_FLT_ISS-T_YNG_'); fltY_lar = S(r'_FLT_LAR_YNG_'); gcY_all = S(r'_GC_(ISS-T|LAR)_YNG_')
    print(f'\n##### OSD-{osd} ({tis}) N53')
    print('Old ISS-T flight animals present:', [short(c) for c in fltO_iss])
    # recorded groups, from NASA's sample table
    rec = {k: list(st.index[st == k]) for k in st.unique()}
    for k, v in rec.items(): print('  recorded group', k, len(v))
    # corrected-by-location groups: ISS-T flight = On ISS, GC and LAR = On Earth
    # old: contrast "GC On Earth" v "SF On ISS"
    cases = []
    if osd == 562:
        recA = rec['29.week...Ground.Control...On.Earth']; recB = rec['29.week...Space.Flight...On.ISS']
        corA = gcO_all; corB = fltO_iss          # GO20 -> Earth, FO18 -> ISS
        cases.append(('old: GC(On Earth) v SF(On ISS)  recorded n=%d v %d  corrected n=%d v %d' % (len(recA), len(recB), len(corA), len(corB)), recA, recB, corA, corB))
        recA2 = rec['29.week...Ground.Control...On.Earth']; recB2 = rec['29.week...Space.Flight...On.Earth']
        cases.append(('old: GC(On Earth) v SF(On Earth)  recorded n=%d v %d  corrected n=%d v %d (LAR only)' % (len(recA2), len(recB2), len(gcO_all), len(fltO_lar)), recA2, recB2, gcO_all, fltO_lar))
        recA3 = rec['12.week...Ground.Control...On.Earth']; recB3 = rec['12.week...Space.Flight...On.ISS']
        cases.append(('young: GC(On Earth) v SF(On ISS)  recorded n=%d v %d  corrected n=%d v %d' % (len(recA3), len(recB3), len(gcY_all), len(fltY_iss)), recA3, recB3, gcY_all, fltY_iss))
        recA4 = rec['12.week...Ground.Control...On.Earth']; recB4 = rec['12.week...Space.Flight...On.Earth']
        cases.append(('young: GC(On Earth) v SF(On Earth)  recorded n=%d v %d  corrected n=%d v %d (LAR only)' % (len(recA4), len(recB4), len(gcY_all), len(fltY_lar)), recA4, recB4, gcY_all, fltY_lar))
        # the n=1 group
        print('  n=1 group in the contrasts table: 29 week & Ground Control & On ISS =', [short(c) for c in rec['29.week...Ground.Control...On.ISS']])
    else:
        recA = rec['29.week...Ground.Control...On.Earth']; recB = rec['29.week...Space.Flight...On.Earth']
        cases.append(('old: GC(On Earth) v SF(On Earth)  recorded n=%d v %d (4 ISS-T + 3 LAR flight)  corrected: ISS-T flight n=%d v GC n=%d' % (len(recA), len(recB), len(fltO_iss), len(gcO_all)), recA, recB, gcO_all, fltO_iss))
        cases.append(('old: same recorded contrast v LAR-only flight n=%d v GC n=%d' % (len(fltO_lar), len(gcO_all)), recA, recB, gcO_all, fltO_lar))
        cases.append(('old: ISS-T flight (n=4) v LAR flight (n=3)  [the two flight cohorts the recorded group pools]', fltO_iss, fltO_lar, fltO_iss, fltO_lar))
    for name, a, b, ca, cb in cases:
        t0, p0, f0 = welch(L, a, b); t1, p1, f1 = welch(L, ca, cb)
        r = stats.spearmanr(t0, t1)[0]
        print(f'  {name}\n     genes FDR<0.05: recorded {nde(f0)}  corrected {nde(f1)}  Jaccard {jacc(f0<0.05, f1<0.05):.2f}  Spearman(t) {r:.3f}')
# ---------------- N57 ----------------
print('\n\n##### N57: are the two cohorts of ground controls different?  (Welch t, log2 norm+1; null = random re-splits of the same 10/6 animals, 200 draws)')
def split_test(L, a, b, label):
    t, p, f = welch(L, a, b)
    n_obs = nde(f); p_obs = int((p < 0.001).sum())
    nulls = []
    pool = np.array(a + b)
    for _ in range(200):
        pr = rng.permutation(pool); pa, pb = list(pr[:len(a)]), list(pr[len(a):])
        _, pp, ff = welch(L, pa, pb); nulls.append(((pp < 0.001).sum(), nde(ff)))
    nul = np.array(nulls)
    print(f'  {label:62s} n={len(a)}v{len(b)}  FDR<0.05 genes={n_obs:5d} (null median {np.median(nul[:,1]):.0f}, max {nul[:,1].max()})  p<0.001 genes={p_obs:5d} (null median {np.median(nul[:,0]):.0f}, 95th {np.percentile(nul[:,0],95):.0f})')
    return n_obs
for osd, g, ncf in [(561, 'GLDS-556', 'Normalized_Counts_GLbulkRNAseq'), (562, 'GLDS-557', 'Normalized_Counts_GLbulkRNAseq'),
                    (580, 'GLDS-573', 'Normalized_Counts'), (771, 'GLDS-674', 'Normalized_Counts_GLbulkRNAseq')]:
    L = load(osd, g, ncf); cols = list(L.columns)
    def S(p): return [c for c in cols if re.search(p, c)]
    print(f'\nOSD-{osd}')
    for age in ('OLD', 'YNG'):
        a = S(rf'_GC_ISS-T_{age}_'); b = S(rf'_GC_LAR_{age}_')
        if osd == 771:   # A6: age field wrong; use the age in the sample NAME
            pass
        if len(a) >= 2 and len(b) >= 2: split_test(L, a, b, f'ground control {age}: ISS-T cohort v LAR cohort')
    for age in ('OLD', 'YNG'):
        a = S(rf'_FLT_ISS-T_{age}_'); b = S(rf'_GC_ISS-T_{age}_'); c = S(rf'_FLT_LAR_{age}_'); d = S(rf'_GC_LAR_{age}_')
        if min(len(a), len(b)) >= 2: split_test(L, a, b, f'(reference) {age}: ISS-T flight v its own ISS-T ground control')
        if min(len(c), len(d)) >= 2: split_test(L, c, d, f'(reference) {age}: LAR flight v its own LAR ground control')
    if osd in (580, 771):
        for age in ('OLD', 'YNG'):
            a = S(rf'_VIV_ISS-T_{age}_'); b = S(rf'_VIV_LAR_{age}_')
            if min(len(a), len(b)) >= 2: split_test(L, a, b, f'vivarium {age}: ISS-T cohort v LAR cohort')
            a = S(rf'_BSL_ISS-T_{age}_'); b = S(rf'_BSL_LAR_{age}_')
            if min(len(a), len(b)) >= 2: split_test(L, a, b, f'basal {age}: ISS-T cohort v LAR cohort')
