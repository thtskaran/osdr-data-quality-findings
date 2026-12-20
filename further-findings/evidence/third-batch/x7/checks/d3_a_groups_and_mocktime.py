"""D3 (OSD-510) part A.
1. NASA's processed groups (SampleTable) and the mock samples' factor values in NASA's study table vs GEO's
   'time after ir'.
2. Proof from NASA's DE table (Group.Mean recomputed from per-sample normalised columns) that each mock group
   pools 12 samples of all collection times.
3. NASA's reported gene counts (Adj.p.value < 0.05) for every irradiated time point against the pooled mocks.
4. Does mock collection time matter? Within the 12 mocks of each genotype, PERMANOVA pseudo-F of the true
   time grouping (6 groups x 2) against every possible partition of the 12 samples into 6 pairs (10395),
   exact permutation p = rank / 10395. Positive control: the same test on the 12 irradiated samples of each
   genotype (time after irradiation should structure them strongly). Also reported: pseudo-F of the rep1/rep2
   grouping (possible batch).
"""
import sys
import os
import re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd
import de_lib as L

D = 'data/OSD-510/'
st = pd.read_csv(D + 'GLDS-510_rna_seq_SampleTable_GLbulkRNAseq.csv', index_col=0)
print('== NASA SampleTable groups')
for g, sub in st.groupby('condition', sort=False):
    print(f'  {g}: n={len(sub)}')

# GEO time after ir
txt = open('downloads/GSE112531_all.txt', encoding='utf-8').read()
geo = {}
for blk in txt.split('^SAMPLE = ')[1:]:
    gsm = blk.split('\n', 1)[0].strip()
    geo[gsm] = (re.search(r'!Sample_title = (.*)', blk).group(1),
                re.search(r'treatment: (.*)', blk).group(1), re.search(r'time after ir: (.*)', blk).group(1))
# NASA study table factor columns
s = pd.read_csv(D + 'OSD-510_metadata_GLDS-510-ISA/s_OSD-510.txt', sep='\t', dtype=str).fillna('')
cols = list(s.columns)
i_t = cols.index('Factor Value[Time of Sample Collection After Treatment]')
print('\n== mock samples: NASA study-table factor values vs GEO (s_OSD-510.txt, columns '
      '"Factor Value[Ionizing Radiation]", "Factor Value[Time of Sample Collection After Treatment]" + Unit)')
for _, r in s.iterrows():
    if r['Factor Value[Ionizing Radiation]'] == 'non-irradiated':
        g = geo[r['Sample Name']]
        print(f"  {r['Sample Name']} | NASA source name {r['Source Name']} | NASA time value '{r.iloc[i_t]}' unit "
              f"'{r.iloc[i_t + 1]}' | GEO: {g[1]}, time after ir {g[2]}")
n_irr_ok = sum(1 for _, r in s.iterrows() if r['Factor Value[Ionizing Radiation]'] != 'non-irradiated')
print(f'  (irradiated samples with a time value in NASA: '
      f'{sum(1 for _, r in s.iterrows() if r["Factor Value[Ionizing Radiation]"] != "non-irradiated" and r.iloc[i_t])} of {n_irr_ok})')

# DE table, selected columns only (file is 360 MB)
hdr = pd.read_csv(D + 'GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv', nrows=0).columns
want = [c for c in hdr if c.startswith('GSM')] + [c for c in hdr if c.startswith('Group.Mean_(non-irradiated')]
want += [c for c in hdr if c.startswith('Adj.p.value_(Cobalt') and
         (c.endswith('v(non-irradiated & Not Applicable & Wild Type)') and 'Wild Type)v' in c or
          c.endswith('v(non-irradiated & Not Applicable & sog1-1)') and 'sog1-1)v' in c)]
de = pd.read_csv(D + 'GLDS-510_rna_seq_differential_expression_GLbulkRNAseq.csv', usecols=want)
print('\n== Group.Mean check for the mock groups')
for gt, lab in (('Wild Type', 'Wild.Type'), ('sog1-1', 'sog1.1')):
    members = list(st.index[st.condition == f'non.irradiated...Not.Applicable...{lab}'])
    col = f'Group.Mean_(non-irradiated & Not Applicable & {gt})'
    d = (de[members].mean(axis=1) - de[col]).abs().max()
    print(f'  {col}: n={len(members)} ({members[0]}..{members[-1]}); max |recomputed - NASA| = {d:.3g}')
print('\n== NASA reported genes, Adj.p.value < 0.05, irradiated time point vs pooled mocks of the same genotype')
for c in [c for c in want if c.startswith('Adj.p.value_')]:
    print(f'  {c}: {(de[c] < 0.05).sum()}')

counts = L.read_counts(D + 'GLDS-510_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv', list(st.index))


def all_pairings(items):
    if not items:
        yield []
        return
    a = items[0]
    for i in range(1, len(items)):
        b = items[i]
        rest = items[1:i] + items[i + 1:]
        for p in all_pairings(rest):
            yield [(a, b)] + p


def pairing_test(title, members):
    tlabel = {m: geo[m][2] for m in members}
    rlabel = {m: ('rep1' if '_rep1_' in geo[m][0] else 'rep2') for m in members}
    c = L.expr_filter(counts[members], 10, 2)
    X = L.log_norm(c).T.values
    idx = {m: i for i, m in enumerate(members)}
    true_f = L.pseudo_f(X, [tlabel[m] for m in members])
    fs = []
    for p in all_pairings(list(members)):
        lab = [None] * len(members)
        for k, (a, b) in enumerate(p):
            lab[idx[a]] = k
            lab[idx[b]] = k
        fs.append(L.pseudo_f(X, lab))
    fs = np.array(fs)
    rank = int((fs >= true_f - 1e-12).sum())
    rep_f = L.pseudo_f(X, [rlabel[m] for m in members])
    print(f'\n== {title}: {c.shape[0]} genes; pseudo-F of true time pairing = {true_f:.3f}; rank {rank} of {len(fs)} '
          f'pairings -> p = {rank/len(fs):.4f}; median pairing pseudo-F {np.median(fs):.3f}, max {fs.max():.3f}')
    print(f'   pseudo-F of rep1 vs rep2 grouping (2 groups of 6): {rep_f:.3f}')
    # pairwise correlations: within-time pair vs other
    cor = np.corrcoef(X)
    same = [cor[idx[a], idx[b]] for a in members for b in members if a < b and tlabel[a] == tlabel[b]]
    diff = [cor[idx[a], idx[b]] for a in members for b in members if a < b and tlabel[a] != tlabel[b]]
    print(f'   mean Pearson r, same-time pairs {np.mean(same):.4f} (n={len(same)}), different-time pairs '
          f'{np.mean(diff):.4f} (n={len(diff)})')
    # time-ordered mean correlation between time groups
    times = list(dict.fromkeys(tlabel[m] for m in members))
    print('   mean r between time groups: ' + '; '.join(
        f'{t1}-{t2}: {np.mean([cor[idx[a], idx[b]] for a in members for b in members if tlabel[a] == t1 and tlabel[b] == t2 and a != b]):.4f}'
        for t1 in times for t2 in times if times.index(t2) >= times.index(t1)))


for gt, lab in (('Wild Type', 'Wild.Type'), ('sog1-1', 'sog1.1')):
    mocks = list(st.index[st.condition == f'non.irradiated...Not.Applicable...{lab}'])
    irr = [x for x in st.index if st.loc[x, 'condition'].startswith('Cobalt') and st.loc[x, 'condition'].endswith(lab)]
    pairing_test(f'CLAIM-RELATED: {gt} mocks (12), does collection time structure them?', mocks)
    pairing_test(f'POSITIVE CONTROL: {gt} irradiated (12), time after irradiation', irr)
