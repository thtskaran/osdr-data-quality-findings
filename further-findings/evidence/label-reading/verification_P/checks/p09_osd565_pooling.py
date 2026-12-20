"""OSD-565: NASA's processed group 'Plant Roots & Treatment 1' holds 15 samples: the main Q1 roots (GSM6604838-840)
and the KFT A, B, C and D tube sets (GSM6604865-876). The depositor compares the tubes with each other and with the
plate set (Q1P, NASA 'Treatment 6'). Does the pooled group mix samples that differ from each other more than the
study's treatment groups differ?

Decided before looking: Welch t-test per gene on log2(normalised + 1), genes with mean >= 10, Benjamini-Hochberg,
count genes at q < 0.05 for every pair of 3-sample root sets: main Q1R, KFT A, B, C, D, plate (Q1P), Q2R, Q3R, Q4R,
clinostat (Q6R). If the tube sets differ from the main Q1 roots by about as many genes as Q1R differs from Q2R-Q4R
and Q6R, then pooling them into one 'Treatment 1' group mixes sets that differ as much as the treatments the study
compares (a material change to NASA's Treatment 1 root contrasts). If they differ by far fewer, pooling is harmless.
Also prints the median Pearson r of each set's samples with each other set (log2).
python3 p09_osd565_pooling.py <data/OSD-565 dir>"""
import sys, os, itertools
import numpy as np, pandas as pd
from scipy import stats

d = sys.argv[1]
nc = pd.read_csv(os.path.join(d, "GLDS-558_rna_seq_Normalized_Counts.csv"), index_col=0)
sets = {
    "Q1R": ["GSM6604838", "GSM6604839", "GSM6604840"],
    "Q2R": ["GSM6604844", "GSM6604845", "GSM6604846"],
    "Q3R": ["GSM6604850", "GSM6604851", "GSM6604852"],
    "Q4R": ["GSM6604856", "GSM6604857", "GSM6604858"],
    "Q6R_clino": ["GSM6604862", "GSM6604863", "GSM6604864"],
    "Q1_KFT_A": ["GSM6604865", "GSM6604866", "GSM6604867"],
    "Q1_KFT_B": ["GSM6604868", "GSM6604869", "GSM6604870"],
    "Q1_KFT_C": ["GSM6604871", "GSM6604872", "GSM6604873"],
    "Q1_KFT_D": ["GSM6604874", "GSM6604875", "GSM6604876"],
    "Q1P_plate": ["GSM6604877", "GSM6604878", "GSM6604879"],
}
cols = [c for v in sets.values() for c in v]
missing = [c for c in cols if c not in nc.columns]
print("columns missing:", missing)
x = nc[cols]
x = x[x.mean(axis=1) >= 10]
lg = np.log2(x + 1)
print("genes with mean >= 10 over these 30 root samples:", lg.shape[0])

names = list(sets)
res = pd.DataFrame(index=names, columns=names, dtype=float)
for a, b in itertools.combinations(names, 2):
    t, p = stats.ttest_ind(lg[sets[a]], lg[sets[b]], axis=1, equal_var=False)
    p = np.nan_to_num(p, nan=1.0)
    q = stats.false_discovery_control(p)
    res.loc[a, b] = res.loc[b, a] = int((q < 0.05).sum())
print("\nGenes at q < 0.05, Welch 3 v 3, every pair of root sets:")
print(res.fillna(0).astype(int).to_string())

cor = np.corrcoef(lg.T.values)
cor = pd.DataFrame(cor, index=cols, columns=cols)
med = pd.DataFrame(index=names, columns=names, dtype=float)
for a in names:
    for b in names:
        v = cor.loc[sets[a], sets[b]].values
        if a == b:
            v = v[np.triu_indices(3, 1)]
        med.loc[a, b] = float(np.median(v))
print("\nMedian Pearson r between samples of each pair of sets (diagonal: within set):")
print(med.round(4).to_string())
