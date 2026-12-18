"""Load raw (RSEM expected) count tables of every mouse RNA-seq study on disk into per-study npz files.
Output: external/verification/v2_tissue_identity/counts/<OSD>.npz (genes, samples, counts float32, file) + manifest.csv
"""
import os, re, sys, csv, glob
import numpy as np, pandas as pd
ROOT='<project>'
OUT=ROOT+'/external/verification/v2_tissue_identity/counts'; os.makedirs(OUT,exist_ok=True)
st=list(csv.DictReader(open(ROOT+'/catalogue/studies.csv')))
ids=[r['study'] for r in st if 'musculus' in r['organism'] and r['has_rnaseq_counts']=='True']
# universe of genes: those in OSD-576 VST (DESeq2-filtered, 25k)
uni=pd.read_csv(ROOT+'/data/OSD-576/GLDS-570_rna_seq_VST_Counts_GLbulkRNAseq.csv',usecols=[0]).iloc[:,0].astype(str)
uni=[g.split('.')[0] for g in uni]
np.save(OUT+'/universe.npy',np.array(uni))
def pick(s):
    fs=os.listdir(f'{ROOT}/data/{s}')
    pats=[r'RSEM_Unnormalized_Counts_GLbulkRNAseq\.csv$', r'RSEM_Unnormalized_Counts\.csv$', r'STAR_Unnormalized_Counts_GLbulkRNAseq\.csv$', r'Unnormalized_Counts\.csv$']
    if s=='OSD-462':
        return [f for f in fs if re.search(r'RSEM_Unnormalized_Counts_(totRNA|mRNA|UPX)_GLbulkRNAseq\.csv$',f)]
    for p in pats:
        m=[f for f in fs if re.search(p,f) and 'rRNArm' not in f and 'ERCC' not in f]
        if m: return m
    return []
man=[]
for s in ids:
    files=pick(s)
    if not files: print('NO FILE',s); continue
    mats=[]
    for f in files:
        df=pd.read_csv(f'{ROOT}/data/{s}/{f}',index_col=0)
        df.index=[str(i).split('.')[0] for i in df.index]
        df=df[~df.index.duplicated()]
        df=df.loc[[i for i in df.index if i.startswith('ENSMUSG')]]
        tag=''
        if s=='OSD-462': tag='|'+re.search(r'Counts_(\w+?)_GL',f).group(1)
        df.columns=[c+tag for c in df.columns]
        mats.append(df)
    df=pd.concat(mats,axis=1)
    totals=df.sum(axis=0).values
    d=df.reindex(uni).fillna(0)
    np.savez_compressed(f'{OUT}/{s}.npz',genes=np.array(uni),samples=np.array(df.columns),counts=d.values.astype(np.float32),totals=totals)
    for c,t in zip(df.columns,totals): man.append((s,c,files[0],float(t)))
    print(s,df.shape,files[0],flush=True)
pd.DataFrame(man,columns=['study','sample','file','total_counts']).to_csv(OUT+'/manifest.csv',index=False)
print(len(man))
