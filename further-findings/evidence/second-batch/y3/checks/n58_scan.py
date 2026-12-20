import pandas as pd
path = 'data/OSD-235/GLDS-235_rna_seq_differential_expression_GLbulkRNAseq.csv'
H = pd.read_csv(path, nrows=0).columns
adj = [c for c in H if c.startswith('Adj.p.value_')]
df = pd.read_csv(path, usecols=adj, low_memory=False)
want = {7203, 9199, 3413}
print('contrasts in OSD-235 with a count equal to a claimed number:')
for c in adj:
    n = int((df[c] < 0.05).sum())
    if n in want: print(n, c.replace('Adj.p.value_', ''))
print('largest counts:')
cnt = sorted(((int((df[c] < 0.05).sum()), c.replace('Adj.p.value_', '')) for c in adj), reverse=True)[:6]
for n, c in cnt: print(n, c)
