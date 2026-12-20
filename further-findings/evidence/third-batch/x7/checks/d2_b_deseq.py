"""D2 (OSD-476) part B: gene counts by my stated method (pydeseq2, see de_lib.py). One model fit per job.
Usage: d2_b_deseq.py <job>
  nasa     : 20 samples, NASA grouping (JSC = 8 samples); A11/A12/A17 vs JSC.
  split    : 20 samples, JSC reps 1-4 and reps 5-8 as separate groups; each site vs reps 1-4 and vs reps 5-8
             (the latter is the power control: same n = 4, the four suspect samples instead of the four used).
  only14   : 16 samples, JSC reps 5-8 left out (the authors' control set); sites vs JSC reps 1-4.
  only58   : 16 samples, JSC reps 1-4 left out; sites vs JSC reps 5-8 (power control).
  mixK     : K = 0..5; 16 samples with a mixed control set of 2 of reps 1-4 + 2 of reps 5-8 (fixed list),
             shows what mixing does at constant n = 4.
"""
import sys
import os
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import de_lib as L

job = sys.argv[1]
D = 'data/OSD-476/'
st = pd.read_csv(D + 'GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
counts = L.read_counts(D + 'GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))
site = {'Apollo.11.regolith': 'A11', 'Apollo.12.regolith': 'A12', 'Apollo.17.regolith': 'A17'}
base = {s: site[c] for s, c in st.condition.items() if c in site}
J14 = ['GSM5691011', 'GSM5691015', 'GSM5691019', 'GSM5691023']
J58 = ['GSM5691027', 'GSM5691028', 'GSM5691029', 'GSM5691030']
MIX = [(J14[0:2] + J58[0:2]), (J14[2:4] + J58[2:4]), ([J14[0], J14[2]] + [J58[0], J58[2]]),
       ([J14[1], J14[3]] + [J58[1], J58[3]]), ([J14[0], J14[3]] + [J58[0], J58[3]]), ([J14[1], J14[2]] + [J58[1], J58[2]])]
t0 = time.time()
sites = ['A11', 'A12', 'A17']
if job == 'nasa':
    cond = dict(base, **{s: 'JSC' for s in J14 + J58})
    r = L.deseq_multi(counts, cond, [(x, 'JSC') for x in sites])
    for (a, b), n in r.items():
        print(f'nasa (20 samples, JSC n=8): {a} vs JSC: {n}', flush=True)
elif job == 'split':
    cond = dict(base, **{s: 'J14' for s in J14}, **{s: 'J58' for s in J58})
    r = L.deseq_multi(counts, cond, [(x, 'J14') for x in sites] + [(x, 'J58') for x in sites] + [('J58', 'J14')])
    for (a, b), n in r.items():
        print(f'split (20 samples, J14 and J58 separate, n=4 each): {a} vs {b}: {n}', flush=True)
elif job == 'only14':
    cond = dict(base, **{s: 'J14' for s in J14})
    r = L.deseq_multi(counts, cond, [(x, 'J14') for x in sites])
    for (a, b), n in r.items():
        print(f'only14 (16 samples): {a} vs JSC reps 1-4: {n}', flush=True)
elif job == 'only58':
    cond = dict(base, **{s: 'J58' for s in J58})
    r = L.deseq_multi(counts, cond, [(x, 'J58') for x in sites])
    for (a, b), n in r.items():
        print(f'only58 (16 samples): {a} vs JSC reps 5-8: {n}', flush=True)
elif job.startswith('mix'):
    k = int(job[3:])
    cond = dict(base, **{s: 'JM' for s in MIX[k]})
    r = L.deseq_multi(counts, cond, [(x, 'JM') for x in sites])
    for (a, b), n in r.items():
        print(f'mix{k} (16 samples, control {MIX[k]}): {a} vs mixed JSC: {n}', flush=True)
print(f'elapsed {time.time()-t0:.0f} s')
