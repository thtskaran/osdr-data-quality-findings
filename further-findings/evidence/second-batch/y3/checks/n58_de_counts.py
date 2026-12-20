"""N58: count genes with adjusted p < 0.05 (and |log2FC| > 1.5) in NASA's DE tables of OSD-235 (liver) and OSD-236 (quadriceps)
for the three comparisons of the paper's Tables 2 and 3 (carcass frozen on dry ice / in LN2 / in RNAlater  versus immediate LN2)."""
import pandas as pd, numpy as np, re
def run(path, label, want):
    H = pd.read_csv(path, nrows=0).columns
    adj = [c for c in H if c.startswith('Adj.p.value_')]
    l2 = {c.replace('Adj.p.value_', ''): 'Log2fc_' + c.replace('Adj.p.value_', '') for c in adj}
    df = pd.read_csv(path, usecols=adj + list(l2.values()), low_memory=False)
    print('\n#####', label, path, 'genes in table:', len(df), 'contrast columns:', len(adj))
    for c in adj:
        k = c.replace('Adj.p.value_', '')
        if any(w(k) for w in want):
            a = df[c]; f = df[l2[k]]
            print(f'  {k}\n     padj<0.05: {(a<0.05).sum():6d}   padj<0.05 & |log2FC|>1.5: {((a<0.05)&(f.abs()>1.5)).sum():6d}   non-NA padj: {a.notna().sum()}')
    return df
# liver, OSD-235: group names are sanitised in the SampleTable but the DE headers use '&'
imm = 'Euthasol IP & Not Applicable & Liquid Nitrogen & Upon euthanasia & 0 day'
want235 = [lambda k, g=g: (f'({g})v({imm})' == k or f'({imm})v({g})' == k) for g in
   ['Euthasol IP & Dry Ice & Liquid Nitrogen & Carcass & 0 day', 'Euthasol IP & Liquid Nitrogen & Liquid Nitrogen & Carcass & 0 day', 'Euthasol IP & RNALater & Liquid Nitrogen & Carcass & 0 day']]
run('data/OSD-235/GLDS-235_rna_seq_differential_expression_GLbulkRNAseq.csv', 'OSD-235 liver, rRNA-containing table', want235)
run('data/OSD-235/GLDS-235_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv', 'OSD-235 liver, rRNA-removed table', want235)
# quadriceps, OSD-236: names Euth_C_DI_ext2, Euth_C_LN2_ext2, Euth_C_RNAlat_ext2 vs Euth_I_LN2 ; ext1 too
want236 = [lambda k, g=g: (k == f'({g})v(Euth_I_LN2)' or k == f'(Euth_I_LN2)v({g})') for g in
   ['Euth_C_DI_ext1', 'Euth_C_DI_ext2', 'Euth_C_LN2_ext1', 'Euth_C_LN2_ext2', 'Euth_C_RNAlat_ext1', 'Euth_C_RNAlat_ext2']]
run('data/OSD-236/GLDS-236_rna_seq_differential_expression.csv', 'OSD-236 quadriceps, standard table', want236)
run('data/OSD-236/GLDS-236_rna_seq_ERCCnorm_differential_expression.csv', 'OSD-236 quadriceps, ERCC-normalised table', want236)
