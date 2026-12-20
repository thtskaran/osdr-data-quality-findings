"""D1 (OSD-38) part C, run in chunks of a few pydeseq2 fits (method in de_lib.py).
Usage: d1_c_chunks.py subsets <start> <end>   -> two-group models FLT(3) vs each 3-of-6 subset of NASA's
                                                'Ground Control & RNALater' group (20 subsets, index 0-19);
                                                index 20 = FLT vs all 6 (two-group model).
       d1_c_chunks.py splits <start> <end>    -> DE-count statistic for the 10 equal 3-vs-3 splits of the group.
"""
import sys
import os
import time
import itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import de_lib as L

job, a0, a1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
D = 'data/OSD-38/'
counts = L.read_counts(D + 'GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')
S = list(counts.columns)
FLT = [s for s in S if '_FLT_' in s]
GC = [s for s in S if '_GC_' in s]
RL = [s for s in S if '_RNAlat_' in s]
short = {s: s.split('_')[3] + '_' + s.split('_')[-1] for s in S}
lab = lambda d: {s: g for g, ss in d.items() for s in ss}
t0 = time.time()
if job == 'subsets':
    combos = [list(c) for c in itertools.combinations(GC + RL, 3)] + [GC + RL]
    for i in range(a0, min(a1, len(combos))):
        comb = combos[i]
        n = L.deseq_count(counts, lab({'FLT': FLT, 'G': comb}), 'FLT', 'G')
        k = sum(s in RL for s in comb)
        print(f'subset {i:2d}: FLT(3) vs {[short[s] for s in comb]} n={len(comb)} rl_in_subset={k}: {n}', flush=True)
elif job == 'splits':
    sp = L.equal_splits(GC + RL)
    for i in range(a0, min(a1, len(sp))):
        a, b = sp[i]
        n = L.deseq_count(counts, lab({'A': a, 'B': b}), 'A', 'B')
        tag = '<== declared split' if set(a) == set(GC) or set(b) == set(GC) else ''
        print(f'split {i}: {[short[s] for s in a]} vs {[short[s] for s in b]}: {n} {tag}', flush=True)
print(f'elapsed {time.time()-t0:.0f} s')
