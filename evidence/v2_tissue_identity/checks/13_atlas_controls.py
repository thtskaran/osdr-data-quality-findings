"""Independent controls: run the SAME model (references = NASA labelled samples, all studies; no leave-out needed since atlas samples are not in NASA data)
on public atlas samples that are certainly what they say (normal tissues of healthy adult mice, different labs):
  Soellner 2017 (E-MTAB-6081, counts): thymus, heart, liver, quadriceps, brain, kidney, colon x 3 animals (+ pancreas/stomach/esophagus/gut shown for information).
  Keane/Mouse Genomes (E-MTAB-2801, FPKM medians): lung, spleen, liver, kidney, heart, muscle, brain, colon, testis x 3 strains.
Reports false-flag rate of the rule (any foreign family >=0.10 or home <0.20) and the foreign fractions of atlas thymus (anatomy null)."""
import sys; sys.path.insert(0,'<project>/research_notes/NASA record verification/v2_tissue_identity/checks')
import numpy as np, pandas as pd
from tilib import *
sm,cpm,genes,sym=load()
A=X+'atlas/'
uni=list(genes); gi={g:i for i,g in enumerate(uni)}
nuis=pd.read_csv(X+'symbols.csv',index_col=0).iloc[:,0]
# nuisance mask as in 11_renormalise
nm=np.zeros(len(uni),bool)
ids={'ENSMUSG00000064339','ENSMUSG00000064337','ENSMUSG00000101111','ENSMUSG00000102070','ENSMUSG00000101249','ENSMUSG00000100862','ENSMUSG00000118841','ENSMUSG00000118866','ENSMUSG00002076161'}
for i,g in enumerate(uni):
    s=str(nuis.get(g,''))
    if g in ids or (64337<=int(g[-8:])<=64372) or s in ('Rn7s1','Rn7s2','Rn7sk','Rpph1','Rmrp','Malat1','Atp6-ps','COX1','COX2','COX3','ND1','ND2','ND3','ND4','ND4L','ND5','ND6','CYTB','ATP6','ATP8') or s.startswith('Rn18s') or s.startswith('Rn28s') or s.startswith('Rn45s'): nm[i]=True
mk=pd.read_csv(X+'markers_final.csv'); gidx=np.array([gi[g] for g in mk.ensembl])
M=Model(sm,cpm,gidx)
# atlas 1 counts
c=pd.read_csv(A+'mouse_counts.txt',sep='\t',header=0,index_col=None)
c.index=[str(i).split('.')[0] for i in pd.read_csv(A+'mouse_tpm.txt',sep='\t',usecols=[0],header=0,index_col=None).index] if False else c.index
raw=pd.read_csv(A+'mouse_counts.txt',sep='\t',index_col=0)
raw.index=[str(i).split('.')[0] for i in raw.index]
print(raw.shape, raw.columns[:3].tolist())
a1=raw.reindex(uni).fillna(0)
cpm_a1=a1.values/np.maximum(a1.values[~nm].sum(axis=0),1)*1e6
a1cls={'Thymus':'thymus','Heart':'heart','Liver':'liver','Quadriceps':'muscle','Brain':'brain','Kidney':'kidney','Colon':'colon'}
rows=[]
def run(y,home,name,src):
    names,Rm=M.design(home,exclude=())
    b=wnnls(y[gidx],Rm); fo,d=fractions(names,b,home)
    hf=fam(home)
    r=dict(src=src,sample=name,home=home,f_home=d.get(hf,0.0))
    for t in MARKER_TISSUES: r['f_'+t]=d.get(t,0.0)
    xs={t:(0.0 if t==hf else d.get(t,0.0)) for t in MARKER_TISSUES if t!='blood'}
    r['max_foreign']=max(xs.values()); r['max_foreign_tissue']=max(xs,key=xs.get)
    r['false_flag']=any(v>=bar(hf,t) for t,v in xs.items()) or (r['f_home']<0.20)
    r['false_flag_flat_0.10_rule']=(r['max_foreign']>=0.10) or (r['f_home']<0.20)
    rows.append(r)
for j,col in enumerate(raw.columns):
    t=col.split('_',2)[2]
    if t in a1cls: run(cpm_a1[:,j],a1cls[t],col,'Soellner2017')
# atlas 2 (Expression Atlas fpkm medians), per strain columns
import xml.etree.ElementTree as ET
lab={g.get('id'):g.get('label') for g in ET.parse(A+'E-MTAB-2801-configuration.xml').getroot().iter('assay_group')}
f=pd.read_csv(A+'E-MTAB-2801-fpkms.tsv',sep='\t',index_col=0).drop(columns='Gene Name')
f.index=[str(i).split('.')[0] for i in f.index]
def med(v):
    p=str(v).split(','); return float(p[2]) if len(p)==5 else float(p[0])
a2cls={'lung':'lung','spleen':'spleen','liver':'liver','kidney':'kidney','heart':'heart','skeletal muscle':'muscle','brain':'brain','colon':'colon'}
for gid,l in lab.items():
    strain,tis=l.split('; ')
    if tis not in a2cls or gid not in f.columns: continue
    v=f[gid].map(med).reindex(uni).fillna(0).values
    y=v/np.maximum(v[~nm].sum(),1e-9)*1e6
    run(y,a2cls[tis],strain+'; '+tis,'Keane2014-MGP')
R=pd.DataFrame(rows); R.to_csv(X+'atlas_controls.csv',index=False)
pd.set_option('display.width',250)
print(R.drop(columns=['src']).round(3).to_string())
print('\nFalse-flag rate on atlas samples:',R.false_flag.sum(),'of',len(R))
print('\nAtlas thymus (anatomy null): foreign fractions'); print(R[R.home=='thymus'][['sample']+['f_'+t for t in MARKER_TISSUES]].round(3).to_string())
