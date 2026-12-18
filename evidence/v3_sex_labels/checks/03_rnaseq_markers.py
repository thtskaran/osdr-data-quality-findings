"""Step 3: for every study with a local RNA-seq counts table (mouse, rat, human), extract counts of sex-marker genes
and library size; write one long table (study, sample, file, gene, count, libsize).
Counts file choice: RSEM unnormalized (not rRNArm) > STAR unnormalized > other *Unnormalized_Counts* > .counts.txt per sample."""
import os, re, glob, sys, pandas as pd, numpy as np
mk=pd.read_csv('external/verification/v3_sex_labels/marker_ids.csv')
mk=mk[mk.ensembl!='NA']
isa=pd.read_csv('external/verification/v3_sex_labels/isa_samples.csv')
org=isa.groupby('study').organism.agg(lambda x:x.dropna().mode().iat[0] if x.notna().any() else '')
spmap={'Mus musculus':'mus_musculus','Rattus norvegicus':'rattus_norvegicus','Homo sapiens':'homo_sapiens'}
rows=[]; log=[]
def pick(d):
    fs=[f for f in os.listdir(d) if re.search(r'Unnormalized_Counts',f) and f.endswith('.csv')]
    def key(f):
        k=0
        if 'rRNArm' in f: k+=10
        if 'STAR' in f: k+=1
        return k
    return sorted(fs,key=key)
for s in sorted(isa.study.unique(), key=lambda x:int(x.split('-')[1])):
    o=org[s]
    if o not in spmap: continue
    d='data/'+s
    fs=pick(d)
    if not fs:
        # per-sample counts.txt (featureCounts)
        cf=sorted(glob.glob(d+'/*.counts.txt'))
        if cf:
            log.append((s,'featureCounts per-sample',len(cf)))
            ids=set(mk[mk.species==spmap[o]].ensembl)
            for f in cf:
                df=pd.read_csv(f,sep='\t',usecols=[0,len(pd.read_csv(f,sep='\t',nrows=1).columns)-1])
                df.columns=['gene','count']; lib=df['count'].sum()
                sname=os.path.basename(f).replace('.counts.txt','')
                for _,r in df[df.gene.isin(ids)].iterrows():
                    rows.append((s,sname,os.path.basename(f),r.gene,r['count'],lib))
        continue
    # for multi-tissue/layout studies with multiple files with different suffixes keep all non-rRNArm
    use=[f for f in fs if 'rRNArm' not in f and 'STAR' not in f] or fs[:1]
    if len(use)>1: use=[f for f in use if re.search('RSEM',f)] or use
    ids=set(mk[mk.species==spmap[o]].ensembl)
    for f in use:
        df=pd.read_csv(os.path.join(d,f),index_col=0)
        df.index=df.index.astype(str).str.replace(r'\.\d+$','',regex=True)
        lib=df.sum(axis=0)
        sub=df[df.index.isin(ids)]
        log.append((s,f,df.shape[1],len(sub)))
        for g,r in sub.iterrows():
            for smp,v in r.items():
                rows.append((s,smp,f,g,v,lib[smp]))
res=pd.DataFrame(rows,columns=['study','sample','file','ensembl','count','libsize'])
res=res.merge(mk[['ensembl','symbol','species']],on='ensembl')
res.to_csv('external/verification/v3_sex_labels/rnaseq_marker_counts.csv',index=False)
print(res.study.nunique(),'studies',res.groupby('study')['sample'].nunique().sum(),'sample-columns')
for l in log: print(l)
