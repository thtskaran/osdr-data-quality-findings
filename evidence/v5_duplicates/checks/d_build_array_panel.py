# Route (d), microarray: read each normalised expression table, keep probe key panel (md5 mod 6 == 0) per sample, plus platform signature.
import glob,os,re,hashlib,csv
import numpy as np,pandas as pd
OUTD='external/verification/v5_duplicates/panels/'
studies={r['study']:r for r in csv.DictReader(open('catalogue/studies.csv'))}
ANN={'ENSEMBL','TAIR','SYMBOL','GENENAME','REFSEQ','ENTREZID','STRING_id','GOSLIM_IDS','ProbesetID','ProbeUID','ProbeName','count_ENSEMBL_mappings','count_gene_mappings','gene_mapping_source'}
def h(k,m): return int(hashlib.md5(k.encode()).hexdigest(),16)%m
rows=[]
for f in sorted(glob.glob('data/OSD-*/*array_normalized_expression*.csv')):
    s=f.split('/')[1]
    hdr=pd.read_csv(f,nrows=0).columns.tolist()
    key='ProbesetID' if 'ProbesetID' in hdr else ('ProbeName' if 'ProbeName' in hdr else 'ProbeUID')
    sc=[c for c in hdr if c not in ANN]
    dt={c:np.float32 for c in sc}
    df=pd.read_csv(f,usecols=[key]+sc,dtype={**dt,key:str})
    df=df.drop_duplicates(key)
    ids=df[key].astype(str).values
    keep=np.array([h(i,6)==0 for i in ids])
    X=df[sc].values[keep].astype(np.float32)
    n=len(rows)
    np.savez_compressed(OUTD+f'arr_{s}_{n}.npz',samples=np.array(sc),probes=ids[keep],X=X,nprobes=len(ids))
    rows.append((s,studies[s]['organism'],key,len(sc),len(ids),int(keep.sum()),os.path.basename(f),f'arr_{s}_{n}.npz'))
with open(OUTD+'arr_index.tsv','w') as o:
    o.write('study\torganism\tkey\tn_samples\tn_probes\tn_panel\ttable\tnpz\n')
    for r in rows: o.write('\t'.join(map(str,r))+'\n')
print("tables",len(rows),"samples",sum(r[3] for r in rows))
