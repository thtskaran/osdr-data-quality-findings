# Route (d), RNA-seq: sample-to-sample comparison across studies (same organism), fixed panel.
import numpy as np,pandas as pd,collections,glob,sys,csv,re
D='external/verification/v5_duplicates/panels/'
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
idx=pd.read_csv(D+'rna_index.tsv',sep='\t')
orgs=idx.organism.unique()
allrows=[];calib=[]
fp_rows=[]
for org in orgs:
    sub=idx[idx.organism==org]
    tabs=[dict(np.load(D+f,allow_pickle=True)) for f in sub.npz]
    cnt=collections.Counter(g for t in tabs for g in set(t['genes']))
    need=0.5*len(tabs) if len(tabs)>4 else 1
    genes=sorted(g for g,c in cnt.items() if c>=need)
    gi={g:i for i,g in enumerate(genes)}
    names=[];study=[];cols=[];fps=[];tots=[]
    M=[]
    for (s,t,tab) in zip(sub.study,sub.table,tabs):
        X=np.zeros((len(genes),len(tab['samples'])),dtype=np.float32)
        for k,g in enumerate(tab['genes']):
            j=gi.get(g)
            if j is not None: X[j]=tab['X'][k]
        M.append(X);names+=list(tab['samples']);study+=[s]*len(tab['samples']);fps+=list(tab['fp']);tots+=list(tab['tot'])
    X=np.concatenate(M,axis=1).T   # samples x genes
    n=X.shape[0];study=np.array(study);names=np.array(names);tots=np.array(tots)
    print(f"{org}: tables {len(tabs)}, samples {n}, panel genes {len(genes)}",flush=True)
    if len(set(study))<2: print('   single study, skipped');continue
    cpm=X/np.maximum(tots[:,None],1)*1e6
    L=np.log2(cpm+1)
    # restrict to panel genes expressed (cpm>=1) in at least 20% of samples
    ok=(cpm>=1).mean(0)>=0.2
    L=L[:,ok];Xc=X[:,ok];print("   expressed panel genes used:",L.shape[1])
    Z=(L-L.mean(1,keepdims=True));Z/=np.linalg.norm(Z,axis=1,keepdims=True)+1e-12
    C=Z@Z.T
    same=study[:,None]==study[None,:]
    # exact fingerprints
    fpd=collections.defaultdict(list)
    for i,f in enumerate(fps): fpd[f].append(i)
    for f,l in fpd.items():
        ss=set(study[l])
        if len(l)>1 and len(ss)>1: fp_rows.append((org,f,[(study[i],names[i]) for i in l]))
    # within-study nearest neighbour r (calibration of 'distinct samples of same experiment')
    C2=np.where(same,-1,C);C_in=np.where(same&~np.eye(n,dtype=bool),C,-1)
    calib.append((org,np.percentile(C_in.max(1)[C_in.max(1)>-1],[5,50,95,99.9]),np.percentile(C2.max(1)[C2.max(1)>-1],[5,50,95,99,99.9])))
    # candidate cross-study pairs
    iu=np.argwhere(np.triu(C2>=0.995,1))
    for i,j in iu:
        both=(Xc[i]>=30)&(Xc[j]>=30)
        scale=np.median(Xc[i][both]/Xc[j][both]) if both.sum()>20 else np.nan
        lr=np.abs(np.log2((Xc[i][both]+1)/(Xc[j][both]+1)))
        fe=np.mean(np.round(X[i])==np.round(X[j]))
        allrows.append((org,study[i],names[i],study[j],names[j],round(float(C2[i,j]),5),round(float(fe),3),round(float(np.median(lr)),3) if both.sum()>20 else None,int(both.sum()),fps[i]==fps[j]))
    del X,L,Z,C,C2,C_in,cpm
df=pd.DataFrame(allrows,columns=['organism','studyA','sampleA','studyB','sampleB','r_log2cpm','frac_counts_identical_all_panel_genes','median_abs_log2ratio_expressed','n_genes_used','full_vector_identical'])
df.to_csv(OUT+'d_rnaseq_pairs_r995.tsv',sep='\t',index=False)
print("candidate cross-study sample pairs r>=0.995:",len(df))
print("study pairs:",len(df.groupby(['studyA','studyB'])))
for org,a,b in calib: print("CALIB",org,"within-study nearest-neighbour r percentiles(5,50,95,99.9):",np.round(a,4),"| max r to any sample of ANOTHER study, percentiles(5,50,95,99,99.9)",np.round(b,4))
with open(OUT+'d_rnaseq_exact_fingerprints.tsv','w') as f:
    f.write('organism\tfingerprint\tmembers\n')
    for o,fp,m in fp_rows: f.write(f"{o}\t{fp}\t{m}\n")
print("exact full-vector duplicates across studies:",len(fp_rows),"groups")
