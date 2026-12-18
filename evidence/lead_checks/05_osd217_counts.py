"""Lead's check: how many genes does NASA's OSD-217 table flag in each comparison, under stated cut-offs?
Two checkers quoted different counts (about 15,300 and about 9,100); this settles which cut-off gives which."""
import pandas as pd, re
f = "data/OSD-217/GLDS-217_rna_seq_differential_expression.csv"
h = pd.read_csv(f, nrows=0).columns
padj = [c for c in h if c.startswith("Adj.p.value_")]
df = pd.read_csv(f, usecols=padj + [c.replace("Adj.p.value_", "Log2fc_") for c in padj])
print("genes in table:", len(df))
seen = set()
for c in padj:
    name = c.replace("Adj.p.value_", "")
    a, b = re.match(r"\((.*)\)v\((.*)\)", name).groups()
    if (b, a) in seen: continue
    seen.add((a, b))
    p, l = df[c], df[c.replace("Adj.p.value_", "Log2fc_")]
    print(f"{name:62s} tested {p.notna().sum():6d} | adj p<0.05: {(p < 0.05).sum():6d} | and |log2FC|>1: {((p < 0.05) & (l.abs() > 1)).sum():6d}")
