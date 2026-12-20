"""D1 (OSD-38) part A.
1. Which samples NASA put in each processed group: read the SampleTable, and prove it from the DE table by
   recomputing NASA's Group.Mean columns from the per-sample normalised columns of the same file.
2. NASA's reported gene counts (Adj.p.value < 0.05) per contrast.
3. Pre-declared equal-split test (pseudo-F part) within NASA's group 'Ground Control & RNALater':
   suspect split = {GC Rep1-3 (G2S1-3)} vs {RNAlat Rep1-3 (rl1-3)}; all 10 distinct 3-vs-3 splits scored.
   Positive controls (known biological contrast, should rank 1 of 10): FLT vs GC within the six BRIC samples;
   RNAlater vs liquid nitrogen within the six preservation-test samples (rl vs n2; 5770 genes in the paper).
4. Sample-to-sample correlation matrix and per-sample depth.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import de_lib as L

D = 'data/OSD-38/'
st = pd.read_csv(D + 'GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
print('== NASA SampleTable (GLDS-38_rna_seq_SampleTable_GLbulkRNAseq.csv)')
for g, sub in st.groupby('condition'):
    print(f'  {g}: n={len(sub)}: {list(sub.index)}')

de = pd.read_csv(D + 'GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv')
samples = list(st.index)
print('\n== Group.Mean check (does NASA group mean = mean of the listed samples\' normalised columns?)')
for g, sub in st.groupby('condition'):
    nm = g.replace('...', ' & ').replace('.', ' ')
    col = f'Group.Mean_({nm})'
    if col not in de.columns:
        print('  column missing', col)
        continue
    calc = de[list(sub.index)].mean(axis=1)
    diff = (calc - de[col]).abs().max()
    print(f'  {col}: max |recomputed - NASA| = {diff:.3g} over {de[col].notna().sum()} genes')
# alternative: mean of GC only
gc = [s for s in samples if '_GC_' in s]
calc_gc = de[gc].mean(axis=1)
print(f"  if the group were GC only: max |mean(GC1-3) - NASA Group.Mean_(Ground Control & RNALater)| = "
      f"{(calc_gc - de['Group.Mean_(Ground Control & RNALater)']).abs().max():.3g}")

print('\n== NASA reported genes, Adj.p.value < 0.05 (file GLDS-38_rna_seq_differential_expression_GLbulkRNAseq.csv)')
for c in [c for c in de.columns if c.startswith('Adj.p.value_')]:
    print(f'  {c}: {(de[c] < 0.05).sum()} (non-missing {de[c].notna().sum()})')

counts = L.read_counts(D + 'GLDS-38_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', samples)
print('\n== library sizes (sum of RSEM gene counts) and qc read_depth')
qc = pd.read_csv(D + 'GLDS-38_rna_seq_qc_metrics_GLbulkRNAseq.csv', index_col='sample')
for s in samples:
    print(f'  {s}: counts {counts[s].sum():,}; read_depth {int(qc.loc[s, "read_depth"]):,}; '
          f'gene_detected_gt10 {qc.loc[s, "gene_detected_gt10"]}')

short = {s: s.split('_')[3] + '_' + s.split('_')[-1] for s in samples}


def split_test(name, members, suspect):
    c = L.expr_filter(counts[members])
    X = L.log_norm(c).T.values
    rows = []
    for a, b in L.equal_splits(members):
        lab = ['A' if s in a else 'B' for s in members]
        f = L.pseudo_f(X, lab)
        is_s = set(a) == set(suspect) or set(b) == set(suspect)
        rows.append((f, is_s, [short[s] for s in a], [short[s] for s in b]))
    rows.sort(key=lambda r: -r[0])
    print(f'\n== equal-split test: {name}; {c.shape[0]} genes pass filter (>=10 counts in >=3 of the 6)')
    for i, (f, is_s, a, b) in enumerate(rows, 1):
        print(f'  rank {i:2d}  pseudo-F {f:7.3f}  {"<== declared split" if is_s else ""}  {a} | {b}')
    r = [i for i, row in enumerate(rows, 1) if row[1]][0]
    print(f'  declared split rank {r} of {len(rows)} -> permutation p = {r}/{len(rows)} = {r/len(rows):.2f}; '
          f'ratio to next-best split {rows[0][0]/rows[1][0]:.2f}' if r == 1 else
          f'  declared split rank {r} of {len(rows)}')


GC = [s for s in samples if '_GC_' in s]
RL = [s for s in samples if '_RNAlat_' in s]
FLT = [s for s in samples if '_FLT_' in s]
N2 = [s for s in samples if '_LN2_' in s]
split_test('CLAIM: NASA group Ground Control & RNALater (GC1-3 + rl1-3); declared split GC vs rl', GC + RL, RL)
split_test('POSITIVE CONTROL 1: FLT1-3 + GC1-3; declared split FLT vs GC', FLT + GC, FLT)
split_test('POSITIVE CONTROL 2: rl1-3 + n2-1..3; declared split RNAlater vs LN2', RL + N2, N2)
split_test('EXTRA: FLT1-3 + rl1-3; declared split FLT vs rl', FLT + RL, RL)

print('\n== Pearson correlation of log2 normalised counts (genes >=10 counts in >=3 of 12)')
c = L.expr_filter(counts)
ln = L.log_norm(c)
cor = np.corrcoef(ln.T.values)
cdf = pd.DataFrame(cor, index=[short[s] for s in samples], columns=[short[s] for s in samples])
pd.set_option('display.width', 250)
print(cdf.round(3).to_string())
print('\nmean correlation within/between blocks:')
blocks = {'FLT': FLT, 'GC': GC, 'rl': RL, 'n2': N2}
for a in blocks:
    line = []
    for b in blocks:
        ia = [samples.index(s) for s in blocks[a]]
        ib = [samples.index(s) for s in blocks[b]]
        vals = [cor[i, j] for i in ia for j in ib if i != j]
        line.append(f'{b}:{np.mean(vals):.4f}')
    print(f'  {a}: ' + '  '.join(line))
