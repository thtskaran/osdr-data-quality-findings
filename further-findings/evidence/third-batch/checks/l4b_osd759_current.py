# OSD-759: the weak pair in weak_all.csv comes from the OLDER-generation table (GLDS-665_rna-seq_differential_expression.csv).
# Repeat the consistency test (r between NASA log2FC and log2((meanA+1)/(meanB+1)), both group means >= 10) on the CURRENT table.
import pandas as pd, numpy as np, re, itertools
d='data/OSD-759/'
f=d+'GLDS-665_rna_seq_differential_expression_GLbulkRNAseq.csv'
st=pd.read_csv(d+'GLDS-665_rna_seq_SampleTable_GLbulkRNAseq.csv'); st.columns=['sample','group']
hdr=pd.read_csv(f,nrows=0).columns
lfcs=[c for c in hdr if c.startswith('Log2fc_')]
de=pd.read_csv(f,usecols=[c for c in hdr if c in set(st['sample'])]+lfcs)
grp=dict(zip(st['sample'],st['group']))
mang=lambda x: re.sub(r'[^A-Za-z0-9_.]','.',x)
out=[]
for c in lfcs:
    a,b=re.match(r'Log2fc_\((.*)\)v\((.*)\)$',c).groups()
    sa=[s for s in de.columns if s in grp and grp[s]==mang(a)]; sb=[s for s in de.columns if s in grp and grp[s]==mang(b)]
    if not sa or not sb: out.append((a,b,len(sa),len(sb),np.nan)); continue
    ma=de[sa].mean(axis=1).values; mb=de[sb].mean(axis=1).values; rec=np.log2((ma+1)/(mb+1)); l=de[c].values
    e=np.isfinite(rec)&np.isfinite(l)&(ma>=10)&(mb>=10); out.append((a,b,len(sa),len(sb),np.corrcoef(rec[e],l[e])[0,1]))
o=pd.DataFrame(out,columns=['a','b','nA','nB','r']); print(o.to_string()); print('min r',o.r.min(),'n contrasts',len(o),'below 0.9:',(o.r<0.9).sum())
print(pd.Series(grp).value_counts())
