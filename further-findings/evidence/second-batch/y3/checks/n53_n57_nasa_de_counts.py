"""Count genes with NASA's adjusted p < 0.05 in every contrast of the RRRM-2 DE tables of OSD-561, 562, 580, 771 (as published)."""
import pandas as pd
for osd, g in [(561, 'GLDS-556'), (562, 'GLDS-557'), (580, 'GLDS-573'), (771, 'GLDS-674')]:
    path = f'data/OSD-{osd}/{g}_rna_seq_differential_expression_GLbulkRNAseq.csv'
    H = pd.read_csv(path, nrows=0).columns
    adj = [c for c in H if c.startswith('Adj.p.value_')]
    df = pd.read_csv(path, usecols=adj, low_memory=False)
    print(f'\n##### OSD-{osd}: NASA table, genes with Adj.p.value < 0.05 per contrast (only contrasts with flight or ground-control groups)')
    rows = []
    for c in adj:
        k = c.replace('Adj.p.value_', '')
        if 'Space Flight' in k and 'Ground Control' in k and k.count('Space Flight') + k.count('Ground Control') == 2:
            rows.append((k, int((df[c] < 0.05).sum()), int(df[c].notna().sum())))
    for k, n, m in sorted(rows):
        print(f'  {n:6d} / {m:6d}  {k}')
