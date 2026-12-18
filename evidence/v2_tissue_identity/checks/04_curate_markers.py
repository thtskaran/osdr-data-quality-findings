"""Curate atlas markers against NASA labelled-sample references: keep marker if its tissue reference >= 3 CPM and >= 3x the reference of every other tissue class.
(Atlas = selection source; NASA labelled references = detectability/specificity check.) Output markers_final.csv"""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
raw=pd.read_csv(X+'atlas_markers_raw.csv')
raw=raw[raw.tissue.isin(MARKER_TISSUES)]
# literature-derived candidate markers (adipocyte-specific secreted/lipid-droplet genes; generic lipogenic genes such as Scd1, Fasn, Acaca, Pck1 are deliberately NOT used because liver expresses them)
# (adipose: Rosen & Spiegelman 2014 Cell; Tabula Muris adipocyte markers; blood/erythroid: globins and erythrocyte membrane genes)
# literature-derived candidate markers for tissues absent from the two atlases (adipose, blood/erythroid)
LIT={'adipose':['Adipoq','Cfd','Plin1','Lep','Retn','Adig','Ucp1','Fabp4','Trarg1','Aqp7','Cidea','Elovl3'],
     'blood':['Hba-a1','Hba-a2','Hbb-bs','Hbb-bt','Hbb-b1','Alas2','Slc4a1','Gypa','Snca','Bpgm','Hemgn','Ahsp','Rhd','Epb42','Spta1','Sptb','Tspo2','Fech','Slc25a37','Dmtn','Klf1','Gata1']}
sym0=pd.read_csv(X+'symbols.csv',index_col=0).iloc[:,0]
s2e={}
for e,v in sym0.items():
    for t in str(v).split('|'): s2e.setdefault(t,e)
lit=[(t,s2e[g],g) for t,gl in LIT.items() for g in gl if g in s2e]
raw=pd.concat([raw[['tissue','ensembl','symbol']],pd.DataFrame(lit,columns=['tissue','ensembl','symbol'])],ignore_index=True).drop_duplicates(['tissue','ensembl'])
gi={g:i for i,g in enumerate(genes)}
raw=raw[raw.ensembl.isin(gi)]
cand=sorted(set(raw.ensembl)); gidx=[gi[g] for g in cand]
M=Model(sm,cpm,gidx)
# family-level reference over ALL classes (not leave-out) for curation
fams={}
for c in M.classes: fams.setdefault(fam(c),[]).append(c)
FR={f:np.median(np.stack([M.ref(c) for c in cs]),axis=0) for f,cs in fams.items()}
keep=[]
cpos={g:i for i,g in enumerate(cand)}
for _,r in raw.iterrows():
    j=cpos[r.ensembl]; t=r.tissue
    own=FR[t][j]
    # competitors = the nine marker-tissue families (the regressors of the mixture model)
    oth=max(FR[f][j] for f in MARKER_TISSUES if f!=t)
    ok=own>=3.0 and own>=3.0*oth
    keep.append(ok)
raw['kept']=keep
raw['sym']=[sym.get(g,g) for g in raw.ensembl]
raw.to_csv(X+'atlas_markers_curated.csv',index=False)
print(raw.groupby('tissue').kept.agg(['sum','size']))
# markers assigned to one tissue only; drop genes claimed by two tissues
fin=raw[raw.kept]
dup=fin.ensembl.value_counts(); fin=fin[fin.ensembl.isin(dup[dup==1].index)]
fin[['tissue','ensembl','sym']].to_csv(X+'markers_final.csv',index=False)
print(fin.groupby('tissue').size())
for t in MARKER_TISSUES: print(t,list(fin[fin.tissue==t].sym[:12]))
