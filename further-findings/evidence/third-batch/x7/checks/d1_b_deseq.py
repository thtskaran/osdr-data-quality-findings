"""D1 (OSD-38) part B: gene counts by my stated method (pydeseq2; see de_lib.py), run in chunks.
Usage: d1_b_deseq.py <job>   job in: full, subsets1, subsets2, splits, poscontrol
  full       : all 12 samples in one model (as NASA does). (a) NASA grouping, FLT vs GC+rl (6);
               (b) corrected grouping with rl as its own group, FLT vs GC (3); (c) power control in the same
               model, FLT vs rl (3) -- the same number of samples, but the suspect three instead of the GC three.
  subsets1/2 : two-group models FLT(3) vs each of the 20 ways of choosing 3 of NASA's 6 'Ground Control &
               RNALater' samples (power-matched control: every subset has n=3), plus FLT vs all 6.
  splits     : DE-count version of the equal-split test: all 10 3-vs-3 splits inside NASA's 6-sample group.
  poscontrol : the same DE-count split test for the two positive-control sets (FLT+GC, rl+n2).
"""
import sys
import os
import time
import itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import de_lib as L

job = sys.argv[1]
D = 'data/OSD-38/'
counts = L.read_counts(D + 'GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
S = list(counts.columns)
FLT = [s for s in S if '_FLT_' in s]
GC = [s for s in S if '_GC_' in s]
RL = [s for s in S if '_RNAlat_' in s]
N2 = [s for s in S if '_LN2_' in s]
short = {s: s.split('_')[3] + '_' + s.split('_')[-1] for s in S}


def lab(d):
    return {s: g for g, ss in d.items() for s in ss}


t0 = time.time()
if job == 'full':
    n = L.deseq_count(counts, lab({'FLT': FLT, 'GCRL': GC + RL, 'N2': N2}), 'FLT', 'GCRL')
    print(f'(a) 12-sample model, NASA grouping, FLT vs GC1-3+rl1-3 (n=3 vs 6): {n}', flush=True)
    n = L.deseq_count(counts, lab({'FLT': FLT, 'GC': GC, 'RL': RL, 'N2': N2}), 'FLT', 'GC')
    print(f'(b) 12-sample model, rl as own group, FLT vs GC1-3 (n=3 vs 3): {n}', flush=True)
    n = L.deseq_count(counts, lab({'FLT': FLT, 'GC': GC, 'RL': RL, 'N2': N2}), 'FLT', 'RL')
    print(f'(c) 12-sample model, rl as own group, FLT vs rl1-3 (n=3 vs 3; power control): {n}', flush=True)
elif job.startswith('subsets'):
    G6 = GC + RL
    combos = list(itertools.combinations(G6, 3))
    half = combos[:10] if job == 'subsets1' else combos[10:]
    if job == 'subsets1':
        n = L.deseq_count(counts, lab({'FLT': FLT, 'G': G6}), 'FLT', 'G')
        print(f'FLT vs all 6 (two-group model): {n}', flush=True)
    for comb in half:
        comb = list(comb)
        n = L.deseq_count(counts, lab({'FLT': FLT, 'G': comb}), 'FLT', 'G')
        k = sum(s in RL for s in comb)
        print(f'FLT vs {[short[s] for s in comb]} (rl in subset: {k}): {n}', flush=True)
elif job == 'splits':
    for a, b in L.equal_splits(GC + RL):
        n = L.deseq_count(counts, lab({'A': a, 'B': b}), 'A', 'B')
        tag = '<== declared split' if set(a) == set(GC) or set(b) == set(GC) else ''
        print(f'{[short[s] for s in a]} vs {[short[s] for s in b]}: {n} {tag}', flush=True)
elif job == 'poscontrol':
    for name, grp, decl in (('FLT+GC', FLT + GC, FLT), ('rl+n2', RL + N2, N2)):
        for a, b in L.equal_splits(grp):
            n = L.deseq_count(counts, lab({'A': a, 'B': b}), 'A', 'B')
            tag = '<== declared split' if set(a) == set(decl) or set(b) == set(decl) else ''
            print(f'{name}: {[short[s] for s in a]} vs {[short[s] for s in b]}: {n} {tag}', flush=True)
print(f'elapsed {time.time()-t0:.0f} s')
