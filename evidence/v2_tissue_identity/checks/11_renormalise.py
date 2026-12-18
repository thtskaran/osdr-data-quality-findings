"""Re-normalise: CPM computed on counts after removing technical/nuisance RNAs whose share swings from 0 to >50% of reads between libraries
(mitochondrial genes, mt-rRNA, 7SK/7SL-like Rn7s*, Rn18s, Rpph1, Rmrp, Malat1, Atp6-ps and four unannotated high-copy ncRNA loci).
Needs raw counts from counts/*.npz. Output cpm2.npy (same row order as samples_meta.csv)."""
import numpy as np, pandas as pd
X='<project>/external/verification/v2_tissue_identity/'
sm=pd.read_csv(X+'samples_meta.csv')
uni=np.load(X+'counts/universe.npy')
sym=pd.read_csv(X+'symbols.csv',index_col=0).iloc[:,0]
nuis_ids={'ENSMUSG00000064339','ENSMUSG00000064337','ENSMUSG00000101111','ENSMUSG00000102070','ENSMUSG00000101249','ENSMUSG00000100862','ENSMUSG00000118841','ENSMUSG00000118866','ENSMUSG00002076161'}
nuis=np.zeros(len(uni),bool)
for i,g in enumerate(uni):
    s=str(sym.get(g,''))
    if g in nuis_ids: nuis[i]=True
    if g.startswith('ENSMUSG00000') and 64337<=int(g[-8:])<=64372: nuis[i]=True   # mitochondrial genome loci ENSMUSG00000064337..064372
    if s in ('Rn7s1','Rn7s2','Rn7sk','Rpph1','Rmrp','Malat1','Atp6-ps') or s.startswith('Rn18s') or s.startswith('Rn28s') or s.startswith('Rn45s') or s in ('COX1','COX2','COX3','ND1','ND2','ND3','ND4','ND4L','ND5','ND6','CYTB','ATP6','ATP8'): nuis[i]=True
print('nuisance genes in universe:',nuis.sum(),[ (g,sym.get(g,'NA')) for g in uni[nuis]][:40])
cpm2=np.zeros((len(sm),len(uni)),dtype=np.float32)
i=0; frac=[]
for s in sm.study.unique():
    z=np.load(X+'counts/%s.npz'%s,allow_pickle=True); c=z['counts']; tot=z['totals']
    n=c.shape[1]
    keep=c[~nuis].sum(axis=0)
    cpm2[i:i+n]=(c/np.maximum(keep,1)[None,:]*1e6).T
    frac.extend(list(1-keep/np.maximum(tot,1)))
    i+=n
sm['nuisance_frac']=frac
sm.to_csv(X+'samples_meta.csv',index=False)
np.save(X+'cpm2.npy',cpm2)
print(sm.groupby('cls').nuisance_frac.describe().round(3).to_string())
