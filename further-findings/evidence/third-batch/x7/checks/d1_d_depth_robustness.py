"""D1 (OSD-38) part D: is the GC-vs-rl separation only a sequencing-depth artefact?
The rl samples have about 19-28 million counts, the GC samples 47-63 million. Two checks of the pre-declared
equal-split test (same 10 splits, same pseudo-F statistic):
  (1) only well-expressed genes (mean normalised count >= 100 in the six samples), where depth noise is small;
  (2) binomial thinning: every GC (and FLT) sample's counts are thinned at random to the mean rl library size,
      repeated 20 times with different seeds; report the rank of the declared split each time.
Positive control for (2): rl vs n2 (similar depths) is unaffected by thinning by construction; FLT vs GC after
thinning both to rl depth should still rank 1 if the method works at that depth.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import de_lib as L

D = 'data/OSD-38/'
counts = L.read_counts(D + 'GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
S = list(counts.columns)
FLT = [s for s in S if '_FLT_' in s]
GC = [s for s in S if '_GC_' in s]
RL = [s for s in S if '_RNAlat_' in s]


def rank_of(c, members, declared, min_mean=None):
    c = L.expr_filter(c[members])
    if min_mean is not None:
        sf = L.size_factors(c)
        c = c[(c / sf).mean(axis=1) >= min_mean]
    X = L.log_norm(c).T.values
    rows = []
    for a, b in L.equal_splits(members):
        f = L.pseudo_f(X, ['A' if s in a else 'B' for s in members])
        rows.append((f, set(a) == set(declared) or set(b) == set(declared)))
    rows.sort(key=lambda r: -r[0])
    r = [i for i, x in enumerate(rows, 1) if x[1]][0]
    nxt = rows[1][0] if r == 1 else rows[0][0]
    return r, rows[r - 1][0], nxt, c.shape[0]


r = rank_of(counts, GC + RL, RL, min_mean=100)
print(f'(1) GC vs rl, genes with mean normalised count >= 100 ({r[3]} genes): rank {r[0]} of 10, '
      f'pseudo-F {r[1]:.3f} (next best {r[2]:.3f})')
r = rank_of(counts, FLT + GC, FLT, min_mean=100)
print(f'    positive control FLT vs GC, same filter ({r[3]} genes): rank {r[0]} of 10, pseudo-F {r[1]:.3f} '
      f'(next best {r[2]:.3f})')

target = int(counts[RL].sum().mean())
print(f'\n(2) binomial thinning of GC and FLT samples to the mean rl library size ({target:,} counts), 20 seeds')
res_claim, res_pos = [], []
for seed in range(20):
    rng = np.random.default_rng(seed)
    th = counts.copy()
    for s in GC + FLT:
        p = target / th[s].sum()
        th[s] = rng.binomial(th[s].values, p)
    a = rank_of(th, GC + RL, RL)
    b = rank_of(th, FLT + GC, FLT)
    res_claim.append(a)
    res_pos.append(b)
    print(f'  seed {seed:2d}: GC vs rl rank {a[0]} (F {a[1]:.3f}, next {a[2]:.3f}); '
          f'FLT vs GC rank {b[0]} (F {b[1]:.3f}, next {b[2]:.3f})')
print(f'  GC vs rl ranked first in {sum(x[0] == 1 for x in res_claim)} of 20; '
      f'FLT vs GC ranked first in {sum(x[0] == 1 for x in res_pos)} of 20')
