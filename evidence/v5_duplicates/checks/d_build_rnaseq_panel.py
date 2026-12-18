# Route (d), RNA-seq: for each study read the unnormalised count table(s) one at a time, keep only a fixed gene panel
# (gene id md5 mod 12 == 0, about 2,500-5,000 genes) and a full-vector fingerprint (md5 of the rounded integer counts over all genes sorted by id).
import glob,os,re,hashlib,sys,json,csv
import numpy as np,pandas as pd
OUTD='external/verification/v5_duplicates/panels/'
studies=[r for r in csv.DictReader(open('catalogue/studies.csv'))]
org={r['study']:r['organism'] for r in studies}
def inpanel(g): return int(hashlib.md5(g.encode()).hexdigest(),16)%12==0
def pick(study):
    fs=[f for f in glob.glob(f'data/{study}/*Unnormalized_Counts*.csv') if 'rRNArm' not in f]
    for key in ('STAR_Unnormalized','FeatureCounts_Unnormalized','RSEM_Unnormalized','Unnormalized_Counts'):
        sel=[f for f in fs if key in f]
        if sel: return sorted(sel)
    return []
done=0;rows=[]
for r in studies:
    s=r['study']; fs=pick(s)
    for f in fs:
        tag=os.path.basename(f)
        hdr=pd.read_csv(f,nrows=0).columns.tolist()
        cols=hdr[1:]
        dt={c:np.float32 for c in cols}; dt[hdr[0]]=str
        df=pd.read_csv(f,dtype=dt)
        ids=df.iloc[:,0].astype(str).values
        # strip Ensembl version if present
        ids=np.array([i.split('.')[0] if i.startswith('ENS') else i for i in ids])
        X=df.iloc[:,1:].values
        order=np.argsort(ids,kind='stable'); ids=ids[order]; X=X[order]
        keep=np.array([inpanel(i) for i in ids])
        fp=[hashlib.md5(np.round(X[:,j]).astype(np.int64).tobytes()).hexdigest() for j in range(X.shape[1])]
        np.savez_compressed(OUTD+f'rna_{s}_{len(rows)}.npz',samples=np.array(cols),genes=ids[keep],X=X[keep].astype(np.float32),fp=np.array(fp),tot=X.sum(0),ngenes=len(ids))
        rows.append((s,org[s],tag,len(cols),len(ids),int(keep.sum()),f'rna_{s}_{len(rows)}.npz'))
        del df,X
    if fs: done+=1
with open(OUTD+'rna_index.tsv','w') as f:
    f.write('study\torganism\ttable\tn_samples\tn_genes\tn_panel\tnpz\n')
    for x in rows: f.write('\t'.join(map(str,x))+'\n')
print("studies with a count table:",done,"; tables:",len(rows),"; samples:",sum(x[3] for x in rows))
