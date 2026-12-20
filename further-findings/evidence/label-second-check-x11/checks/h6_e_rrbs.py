# Test 3 (stated before running): the paper says Fgf21, Gm7097, Bsnd are hypermethylated in Space GS cells and Gm15562 is hypomethylated in Ground.
# RRBS deposit GSE279277 has title and characteristics in agreement (Space-n = F1A-*, 'in ISS'; Ground-n = BU1A-*, 'on earth').
# Expect: mean methylation near the TSS higher in F1A_* than in BU1A_* for these genes. This ties the RRBS Space label to the paper's direction.
import pandas as pd, numpy as np, gzip
f='downloads/rrbs.tsv.gz'
genes={'Fgf21','Gm15562','Bsnd','Gm7097','Trp53','Pten','Rad51'}
rows=[]
for ch in pd.read_csv(f,sep='\t',chunksize=200000,low_memory=False):
    rows.append(ch[ch.gene_name.isin(genes)])
d=pd.concat(rows); print(len(d))
meth=[c for c in d.columns if c.endswith('.methylation')]; cov=[c for c in d.columns if c.endswith('.cov')]
for g in sorted(genes):
    x=d[(d.gene_name==g)&(d.distance.abs()<=2000)]
    out={}
    for c in meth:
        k=c.replace('.methylation','.cov')
        w=x[k].fillna(0); m=x[c]
        ok=m.notna()&(w>0)
        out[c.replace('.methylation','')]=(round(float((m[ok]*w[ok]).sum()/w[ok].sum()),1) if ok.sum() else None, int(ok.sum()))
    print(g,'CpGs within 2kb of TSS:',len(x)); print('  ',out)
