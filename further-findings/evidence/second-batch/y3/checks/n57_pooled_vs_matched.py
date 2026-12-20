"""N57: effect of pooling ground controls of the two cohorts (ISS-T and LAR) into one comparison group.
For each study and age, Welch t + BH on log2(NASA normalised counts + 1), the same test for all columns:
 flight(cohort X) v pooled GC (as NASA's contrasts)   |  v matched GC (same cohort)  |  v the other cohort's GC.
Cohort and age are taken from the sample NAME (OSD-771's Age factor is wrong for 16 samples, finding A6)."""
import pandas as pd, numpy as np, re
from scipy import stats
D = 'data/OSD-%d/'
def bh(p):
    p = np.asarray(p); n = len(p); o = np.argsort(p); r = np.empty(n); r[o] = p[o]*n/np.arange(1, n+1)
    r2 = np.minimum.accumulate(r[o][::-1])[::-1]; out = np.empty(n); out[o] = np.minimum(r2, 1); return out
def n_de(L, a, b):
    t, p = stats.ttest_ind(L[a].values, L[b].values, axis=1, equal_var=False); p = np.nan_to_num(p, nan=1.0)
    return int((bh(p) < 0.05).sum()), t
for osd, g, ncf in [(561, 'GLDS-556', 'Normalized_Counts_GLbulkRNAseq'), (562, 'GLDS-557', 'Normalized_Counts_GLbulkRNAseq'),
                    (580, 'GLDS-573', 'Normalized_Counts'), (771, 'GLDS-674', 'Normalized_Counts_GLbulkRNAseq')]:
    N = pd.read_csv(D % osd + f'{g}_rna_seq_{ncf}.csv', index_col=0)
    L = np.log2(N[N.median(axis=1) > 0] + 1); cols = list(L.columns)
    S = lambda p: [c for c in cols if re.search(p, c)]
    print(f'\nOSD-{osd}  (genes tested {L.shape[0]})')
    print('  age cohort-of-flight  n_flight | v pooled GC (n)  | v matched GC (n) | v other cohort GC (n) | matched-vs-pooled Spearman(t)')
    for age in ('YNG', 'OLD'):
        for coh in ('ISS-T', 'LAR'):
            fl = S(rf'_FLT_{coh}_{age}_'); oth = 'LAR' if coh == 'ISS-T' else 'ISS-T'
            gm = S(rf'_GC_{coh}_{age}_'); go = S(rf'_GC_{oth}_{age}_'); gp = gm + go
            if len(fl) < 2 or len(gm) < 2 or len(go) < 2: continue
            a, ta = n_de(L, fl, gp); b, tb = n_de(L, fl, gm); c, tc = n_de(L, fl, go)
            rho = stats.spearmanr(ta, tb)[0]
            print(f'  {age} {coh:6s} flight n={len(fl)} | {a:5d} ({len(gp):2d}) | {b:5d} ({len(gm):2d}) | {c:5d} ({len(go):2d}) | {rho:.2f}')
