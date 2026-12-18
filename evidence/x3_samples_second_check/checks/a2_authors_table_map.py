# Map each NASA count-table library to a column of the authors' deposited per-sample CPM tables (GEO supplementary xlsx copies),
# by correlation of CPM across the genes listed in the authors' tables. Independent of any sample titles.
import pandas as pd, numpy as np, openpyxl
d='data/OSD-217/'
def rd(f):
    wb=openpyxl.load_workbook(d+f,read_only=True); ws=wb.active
    rows=list(ws.iter_rows(values_only=True)); df=pd.DataFrame(rows[1:],columns=rows[0]); return df
L=rd('GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx'); R=rd('GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx')
print(L.shape,R.shape)
cols=[c for c in L.columns if c.startswith('X')]
print(cols); print([c for c in R.columns if c.startswith('X')]==cols)
a=pd.concat([L.set_index('GeneID')[cols],R.set_index('GeneID')[cols]]); a=a[~a.index.duplicated()].astype(float)
raw=pd.read_csv(d+'GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
cpm=raw/raw.sum()*1e6
g=[x for x in a.index if x in cpm.index]; print('genes shared',len(g))
A=np.log2(a.loc[g]+1); B=np.log2(cpm.loc[g]+1)
C=pd.DataFrame({n:{c:np.corrcoef(A[c],B[n])[0,1] for c in cols} for n in B.columns}).T
pd.set_option('display.width',250)
print(C.round(3).to_string())
print('\nbest match per NASA library:')
for n in C.index:
    s=C.loc[n].sort_values(ascending=False); print(f'{n:25s} -> {s.index[0]:14s} r={s.iloc[0]:.3f} (2nd {s.index[1]} r={s.iloc[1]:.3f})')
# check ratio scale: authors' cpm vs ours
best={n:C.loc[n].idxmax() for n in C.index}
for n in list(C.index)[:12]:
    print(n,best[n],'median ratio authors/ours',np.median((a.loc[g,best[n]]+0.01)/(cpm.loc[g,n]+0.01)).round(3))
