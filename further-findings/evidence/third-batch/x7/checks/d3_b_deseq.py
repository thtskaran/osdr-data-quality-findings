"""D3 (OSD-510) part B: gene counts by my stated method (pydeseq2, see de_lib.py), wild-type samples only
(24 samples; both designs use the same 24 samples, so the comparison is like with like).
Usage: d3_b_deseq.py <job>
  pooled  : NASA's grouping: 6 irradiated time groups (n=2 each) + one mock group of all 12 mocks.
            Contrasts: every irradiated time point vs pooled mocks.
  matched : mocks split by GEO collection time (6 mock groups, n=2 each).
            Contrasts: every irradiated time point vs its time-matched mock pair, and (power-matched control,
            same n=2) the 20 min and 24 h irradiated groups vs every non-matched mock pair.
  pooled48: NASA's grouping with all 48 samples (both genotypes), for comparison with NASA's own counts.
"""
import sys
import os
import re
import time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import de_lib as L

job = sys.argv[1]
D = 'data/OSD-510/'
st = pd.read_csv(D + 'GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
counts = L.read_counts(D + 'GLDS-510_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))
txt = open('downloads/GSE112531_all.txt', encoding='utf-8').read()
geo = {}
for blk in txt.split('^SAMPLE = ')[1:]:
    gsm = blk.split('\n', 1)[0].strip()
    geo[gsm] = (re.search(r'treatment: (.*)', blk).group(1), re.search(r'time after ir: (.*)', blk).group(1),
                re.search(r'genotype: (.*)', blk).group(1))
T = ['20min', '1h30min', '3h', '6h', '12h', '24h']
wt = [s for s in st.index if geo[s][2] == 'wild-type']
t0 = time.time()
if job in ('pooled', 'pooled48'):
    use = wt if job == 'pooled' else list(st.index)
    cond = {}
    for s in use:
        tr, tm, g = geo[s]
        gg = 'WT' if g == 'wild-type' else 'SOG'
        cond[s] = f'{gg}_mock' if tr == 'mock' else f'{gg}_IR_{tm}'
    r = L.deseq_multi(counts, cond, [(f'WT_IR_{t}', 'WT_mock') for t in T])
    for (a, b), n in r.items():
        print(f'{job} ({len(use)} samples; WT mocks pooled n=12): {a} vs {b}: {n}', flush=True)
elif job == 'matched':
    cond = {s: (f'mock_{geo[s][1]}' if geo[s][0] == 'mock' else f'IR_{geo[s][1]}') for s in wt}
    pairs = [(f'IR_{t}', f'mock_{t}') for t in T]
    pairs += [('IR_20min', f'mock_{t}') for t in T if t != '20min']
    pairs += [('IR_24h', f'mock_{t}') for t in T if t != '24h']
    r = L.deseq_multi(counts, cond, pairs)
    for (a, b), n in r.items():
        tag = 'time-matched' if a.split('_')[1] == b.split('_')[1] else 'non-matched (power control)'
        print(f'matched model (24 WT samples; mocks by time n=2): {a} vs {b}: {n}  [{tag}]', flush=True)
print(f'elapsed {time.time()-t0:.0f} s')
