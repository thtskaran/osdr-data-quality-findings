"""D2 (OSD-476) part A.
1. NASA's processed groups (SampleTable) and proof from the DE table (Group.Mean recomputed from per-sample
   normalised columns) that the JSC-1A group has 8 samples.
2. NASA's reported gene counts (Adj.p.value < 0.05) for each Apollo site against JSC-1A.
3. GEO sample codes and descriptions (from the downloaded GSE188852 text): which samples the depositor marks
   as not used.
4. Which JSC-1A samples did the authors' own analysis use? From the GEO supplementary spreadsheet
   (by-Apollo-Site), recompute log2(mean site / mean JSC) from the per-sample expression columns with JSC reps
   1-4, JSC reps 5-8, and all 8, and correlate with the authors' reported logFC (L1/L2/L3 vs JSC1).
5. Pre-declared equal-split test inside NASA's 8-sample JSC-1A group: declared split = reps 1-4
   (GSM5691011/15/19/23) vs reps 5-8 (GSM5691027-30); all 35 distinct 4-vs-4 splits scored by pseudo-F.
   Positive controls (declared split should rank 1 of 35): A12 (4) + JSC reps 1-4; A17 (4) + JSC reps 1-4
   (the weakest site effect in the paper, 113 genes).
"""
import sys
import os
import re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import de_lib as L

D = 'data/OSD-476/'
G = 'downloads/'
st = pd.read_csv(D + 'GLDS-476_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
print('== NASA SampleTable')
for g, sub in st.groupby('condition'):
    print(f'  {g}: n={len(sub)}: {list(sub.index)}')
de = pd.read_csv(D + 'GLDS-476_rna_seq_differential_expression_GLbulkRNAseq.csv')
print('\n== Group.Mean check')
name = {'JSC.1A.lunar.simulant': 'JSC-1A lunar simulant', 'Apollo.11.regolith': 'Apollo 11 regolith',
        'Apollo.12.regolith': 'Apollo 12 regolith', 'Apollo.17.regolith': 'Apollo 17 regolith'}
for g, sub in st.groupby('condition'):
    col = f'Group.Mean_({name[g]})'
    d = (de[list(sub.index)].mean(axis=1) - de[col]).abs().max()
    print(f'  {col}: n={len(sub)}, max |recomputed - NASA| = {d:.3g}')
jsc = list(st.index[st.condition == 'JSC.1A.lunar.simulant'])
j14 = jsc[:4]
j58 = jsc[4:]
d = (de[j14].mean(axis=1) - de['Group.Mean_(JSC-1A lunar simulant)']).abs().max()
print(f'  if JSC group were reps 1-4 only: max diff = {d:.3g}')
print('\n== NASA reported genes, Adj.p.value < 0.05')
for c in [c for c in de.columns if c.startswith('Adj.p.value_') and 'JSC' in c.split(')v(')[1]]:
    print(f'  {c}: {(de[c] < 0.05).sum()} (non-missing {de[c].notna().sum()})')

print('\n== GEO GSE188852 sample codes (Sample_description lines)')
txt = open(G + 'GSE188852_all.txt', encoding='utf-8').read()
code = {}
for blk in txt.split('^SAMPLE = ')[1:]:
    gsm = blk.split('\n', 1)[0].strip()
    title = re.search(r'!Sample_title = (.*)', blk).group(1)
    descs = re.findall(r'!Sample_description = (.*)', blk)
    age = re.search(r'!Sample_characteristics_ch1 = age: (.*)', blk).group(1)
    code[descs[0].strip()] = gsm
    print(f'  {gsm} | {title} | age: {age} | ' + ' || '.join(descs))

print('\n== authors\' spreadsheet: which JSC samples reproduce their logFC?')
xl = pd.read_excel(G + 'GSE188852_Ferl_Paul_Lunar-DiffExp-by-Apollo-Site_20211030.xlsx', sheet_name='Sheet1')
cols = [c for c in xl.columns if re.match(r'P\d[JL]', str(c))]
grp = {'L1': [c for c in cols if re.match(r'P\dL1', c)], 'L2': [c for c in cols if re.match(r'P\dL2', c)],
       'L3': [c for c in cols if re.match(r'P\dL3', c)],
       'JSC1': [c for c in cols if c.endswith('JSC1')], 'JSC2': [c for c in cols if c.endswith('JSC2')]}
print('  groups in spreadsheet:', {k: [f'{c}={code.get(c, "?")}' for c in v] for k, v in grp.items()})
X = xl[cols].apply(pd.to_numeric, errors='coerce')
for site in ('L1', 'L2', 'L3'):
    rep = pd.to_numeric(xl[f'{site}vsJSC1_logFC'], errors='coerce')
    for ctl_name, ctl in (('JSC reps 1-4', grp['JSC1']), ('JSC reps 5-8', grp['JSC2']),
                          ('all 8 JSC', grp['JSC1'] + grp['JSC2'])):
        lfc = np.log2((X[grp[site]].mean(axis=1) + 0.01) / (X[ctl].mean(axis=1) + 0.01))
        ok = rep.notna() & np.isfinite(lfc)
        r = np.corrcoef(rep[ok], lfc[ok])[0, 1]
        mad = np.median(np.abs(rep[ok] - lfc[ok]))
        print(f'  {site}vsJSC1_logFC vs recomputed with {ctl_name}: Pearson r = {r:.4f}, '
              f'median |diff| = {mad:.3f} (n genes {ok.sum()})')
    if site == 'L1':
        for drop in grp['L1']:
            keep = [c for c in grp['L1'] if c != drop]
            lfc = np.log2((X[keep].mean(axis=1) + 0.01) / (X[grp['JSC1']].mean(axis=1) + 0.01))
            ok = rep.notna() & np.isfinite(lfc)
            print(f'    L1 without {drop} ({code.get(drop)}): r = {np.corrcoef(rep[ok], lfc[ok])[0, 1]:.4f}, '
                  f'median |diff| = {np.median(np.abs(rep[ok] - lfc[ok])):.3f}')

counts = L.read_counts(D + 'GLDS-476_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))
qc = pd.read_csv(D + 'GLDS-476_rna_seq_qc_metrics_GLbulkRNAseq.csv', index_col='sample')
print('\n== per-sample library size and QC')
for s in st.index:
    print(f'  {s} {st.loc[s, "condition"]}: counts {counts[s].sum():,}; read_depth {int(qc.loc[s, "read_depth"]):,}; '
          f'rRNA {qc.loc[s, "rrna_contamination"]}; genes>10 {qc.loc[s, "gene_detected_gt10"]}')


def split_test(title, members, declared):
    c = L.expr_filter(counts[members], 10, 4)
    Xl = L.log_norm(c).T.values
    rows = []
    for a, b in L.equal_splits(members):
        f = L.pseudo_f(Xl, ['A' if s in a else 'B' for s in members])
        rows.append((f, set(a) == set(declared) or set(b) == set(declared), a, b))
    rows.sort(key=lambda r: -r[0])
    r = [i for i, row in enumerate(rows, 1) if row[1]][0]
    print(f'\n== equal-split test: {title}; {c.shape[0]} genes (>=10 counts in >=4 of 8); {len(rows)} splits')
    for i, (f, dec, a, b) in enumerate(rows[:6], 1):
        print(f'  rank {i:2d} pseudo-F {f:6.3f} {"<== declared" if dec else ""} {a} | {b}')
    print(f'  ... lowest pseudo-F {rows[-1][0]:.3f}; median {np.median([x[0] for x in rows]):.3f}')
    print(f'  declared split rank {r} of {len(rows)} -> permutation p = {r}/{len(rows)} = {r/len(rows):.3f}'
          + (f'; ratio to next-best {rows[0][0]/rows[1][0]:.2f}' if r == 1 else ''))


a12 = list(st.index[st.condition == 'Apollo.12.regolith'])
a17 = list(st.index[st.condition == 'Apollo.17.regolith'])
split_test('CLAIM: NASA JSC-1A group (8); declared reps 1-4 vs reps 5-8', jsc, j58)
split_test('POSITIVE CONTROL: A12 (4) + JSC reps 1-4; declared A12 vs JSC', a12 + j14, a12)
split_test('POSITIVE CONTROL (weak): A17 (4) + JSC reps 1-4; declared A17 vs JSC', a17 + j14, a17)
split_test('EXTRA: A12 (4) + JSC reps 5-8; declared A12 vs JSC reps 5-8', a12 + j58, a12)

print('\n== mean Pearson correlation of log2 normalised counts between blocks (all 20 samples)')
c = L.expr_filter(counts, 10, 3)
cor = np.corrcoef(L.log_norm(c).T.values)
S = list(st.index)
a11 = list(st.index[st.condition == 'Apollo.11.regolith'])
blocks = {'JSC1-4': j14, 'JSC5-8': j58, 'A11': a11, 'A12': a12, 'A17': a17}
for x in blocks:
    print(f'  {x:7s}' + ''.join(f'  {y}:{np.mean([cor[S.index(p), S.index(q)] for p in blocks[x] for q in blocks[y] if p != q]):.4f}' for y in blocks))
