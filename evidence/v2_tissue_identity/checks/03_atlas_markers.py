"""Tissue marker genes from two public mouse tissue atlases (independent of NASA data).
 Atlas 1: Soellner et al. 2017 Sci Data (ArrayExpress E-MTAB-6081), C57BL/6 male, 3 animals x 13 tissues, TPM:
          thymus, heart, liver, quadriceps(muscle), brain, kidney, colon, duodenum, jejunum, ileum, stomach, pancreas, esophagus.
 Atlas 2: Expression Atlas E-MTAB-2801 (Keane/Mouse Genomes Project strain RNA-seq), C57BL/6, CD1, DBA/2J; brain, colon, heart(DBA,CD1),
          kidney, liver, lung, skeletal muscle, spleen, testis (FPKM; median of the 5 reported quantile values).
Specificity of gene g for tissue T in atlas A: log2((x_T+1)/(max_{other tissue in A} x+1)); markers = top N with x_T >= minexpr.
Lung and spleen come only from atlas 2, thymus only from atlas 1; tissues in both: the gene must be in the top list by the mean specificity over both atlases.
"""
import numpy as np, pandas as pd, re
ROOT='<project>'
X=ROOT+'/external/verification/v2_tissue_identity/'
A=X+'atlas/'
sym=pd.read_csv(ROOT+'/data/OSD-576/GLDS-570_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL')['SYMBOL']
sym.to_csv(X+'symbols.csv')
# atlas 1
t=pd.read_csv(A+'mouse_tpm.txt',sep='\t',index_col=0)
t.columns=[c.split('_',2)[2] for c in t.columns]
a1=t.T.groupby(level=0).mean().T   # mean of 3 animals
a1.columns=[c.lower() for c in a1.columns]
a1=a1.rename(columns={'quadriceps':'muscle'})
# atlas 2
f=pd.read_csv(A+'E-MTAB-2801-fpkms.tsv',sep='\t',index_col=0).drop(columns='Gene Name')
import xml.etree.ElementTree as ET
lab={g.get('id'):g.get('label') for g in ET.parse(A+'E-MTAB-2801-configuration.xml').getroot().iter('assay_group')}
def med(v):
    p=str(v).split(',')
    return float(p[2]) if len(p)==5 else float(p[0])
f=f.apply(lambda col: col.map(med))
f.columns=[lab[c].split('; ')[1].replace('skeletal muscle','muscle') for c in f.columns]
strains=[lab[k].split('; ')[0] for k in lab]
a2=f.T.groupby(level=0).mean().T
print(a1.shape,a2.shape,list(a1.columns),list(a2.columns))
a1.to_csv(X+'atlas1_tpm.csv'); a2.to_csv(X+'atlas2_fpkm.csv')
def spec(a,minexpr):
    out={}
    L=np.log2(a+1)
    for tcol in a.columns:
        others=a.drop(columns=tcol).max(axis=1)
        s=np.log2(a[tcol]+1)-np.log2(others+1)
        s[a[tcol]<minexpr]=-np.inf
        out[tcol]=s
    return pd.DataFrame(out)
s1=spec(a1,10); s2=spec(a2,10)
N=100
mk={}
for tis in ['thymus','heart','liver','muscle','brain','kidney','colon','lung','spleen','pancreas','stomach','esophagus','testis']:
    cand=[]
    if tis in s1: cand.append(s1[tis])
    if tis in s2: cand.append(s2[tis])
    sc=pd.concat(cand,axis=1,join='inner').mean(axis=1) if len(cand)>1 else cand[0]
    # for tissues in both, require positive specificity in each
    if len(cand)>1:
        ok=(cand[0]>1)&(cand[1]>1); sc=sc[ok.reindex(sc.index).fillna(False)]
    sc=sc[np.isfinite(sc)].sort_values(ascending=False)
    mk[tis]=list(sc.index[:N])
rows=[(t,g,sym.get(g,g)) for t,gs in mk.items() for g in gs]
pd.DataFrame(rows,columns=['tissue','ensembl','symbol']).to_csv(X+'atlas_markers_raw.csv',index=False)
for t,g in mk.items(): print(t,len(g),[sym.get(x,x) for x in g[:15]])
