# Compare two bulk-RNAseq OSDR studies on their shared sample columns.
# usage: pair_compare_rnaseq.py OSD_A OSD_B   (reads data/OSD-A, data/OSD-B)
import sys,glob,os,re
import pandas as pd,numpy as np
A,B=sys.argv[1],sys.argv[2]
def find(n,pat):
    f=glob.glob(f'data/OSD-{n}/*{pat}*');return f[0] if f else None
def md5tab(n):
    f=find(n,'raw_md5sum')
    if not f: return {}
    t=pd.read_csv(f,sep='\t',header=None,names=['f','md5'])
    d={}
    for fn,m in zip(t.f,t.md5):
        k=re.sub(r'_GLbulkRNAseq.*$','',fn) if fn.endswith('.gz') else None
        if k: d[fn]=m
    return d
ma,mb=md5tab(A),md5tab(B)
print("== raw fastq md5 (from each study's raw_md5sum tsv)")
print(A,len(ma),"files;",B,len(mb),"files")
common=set(ma)&set(mb)
print("same filename in both:",len(common),"; identical md5 among them:",sum(ma[k]==mb[k] for k in common))
# by md5 irrespective of name
inv_b={}
for k,v in mb.items(): inv_b.setdefault(v,[]).append(k)
hits=[(k,inv_b[v]) for k,v in ma.items() if v in inv_b]
print("files of",A,"whose md5 occurs in",B,":",len(hits))
for t in ['STAR_Unnormalized_Counts_GLbulkRNAseq.csv','RSEM_Unnormalized_Counts_GLbulkRNAseq.csv','Normalized_Counts_GLbulkRNAseq.csv','VST_Counts_GLbulkRNAseq.csv']:
    fa=[f for f in glob.glob(f'data/OSD-{A}/*{t}') if 'rRNArm' not in f];fb=[f for f in glob.glob(f'data/OSD-{B}/*{t}') if 'rRNArm' not in f]
    if not fa or not fb: print(t,'missing');continue
    a=pd.read_csv(fa[0],index_col=0);b=pd.read_csv(fb[0],index_col=0)
    sh=[c for c in a.columns if c in b.columns]
    g=a.index.intersection(b.index)
    print(f"== {t}: A {a.shape} B {b.shape} shared samples {len(sh)} shared genes {len(g)}")
    ex=0;res=[]
    for c in sh:
        x=a.loc[g,c].values.astype(float);y=b.loc[g,c].values.astype(float)
        res.append((c,np.abs(x-y).max(),np.corrcoef(x,y)[0,1],(x==y).mean()))
    r=pd.DataFrame(res,columns=['sample','maxabs','pearson','frac_equal'])
    print("identical (maxabs==0):",(r.maxabs==0).sum(),"of",len(r),"; min pearson",r.pearson.min() if len(r) else None,"; min frac equal",r.frac_equal.min() if len(r) else None)
    if len(r) and (r.maxabs>0).any(): print(r[r.maxabs>0].to_string())
