# Route (d), microarray: sample-to-sample comparison across studies on the same platform (same organism, probe sets overlapping >=80%).
import numpy as np,pandas as pd,collections
D='external/verification/v5_duplicates/panels/'
OUT='research_notes/NASA record verification/v5_duplicates/checks/'
idx=pd.read_csv(D+'arr_index.tsv',sep='\t')
tabs=[dict(np.load(D+f,allow_pickle=True)) for f in idx.npz]
sets=[set(t['probes']) for t in tabs]
# union-find on probe set overlap
par=list(range(len(tabs)))
def find(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
for i in range(len(tabs)):
    for j in range(i+1,len(tabs)):
        if idx.organism[i]!=idx.organism[j]: continue
        inter=len(sets[i]&sets[j]); 
        if inter/ max(1,min(len(sets[i]),len(sets[j])))>=0.8 and inter/max(len(sets[i]),len(sets[j]))>=0.5: par[find(i)]=find(j)
groups=collections.defaultdict(list)
for i in range(len(tabs)): groups[find(i)].append(i)
rows=[];calib=[]
for g,mem in groups.items():
    if len(mem)<2: continue
    probes=sorted(set.intersection(*[sets[i] for i in mem])) if len(mem)<=3 else None
    cnt=collections.Counter(p for i in mem for p in sets[i])
    probes=sorted(p for p,c in cnt.items() if c>=0.8*len(mem))
    pi={p:k for k,p in enumerate(probes)}
    M=[];names=[];study=[]
    for i in mem:
        t=tabs[i];X=np.full((len(probes),len(t['samples'])),np.nan,dtype=np.float32)
        for k,p in enumerate(t['probes']):
            j=pi.get(p)
            if j is not None: X[j]=t['X'][k]
        M.append(X);names+=list(t['samples']);study+=[idx.study[i]]*len(t['samples'])
    X=np.concatenate(M,axis=1).T;study=np.array(study);names=np.array(names)
    ok=~np.isnan(X).any(0)&(X.std(0)>0);X=X[:,ok]
    print(f"group of {len(mem)} tables ({idx.organism[mem[0]]}, studies {sorted(set(study))[:6]}...): samples {len(study)}, probes used {X.shape[1]}",flush=True)
    Z=X-X.mean(1,keepdims=True);Z/=np.linalg.norm(Z,axis=1,keepdims=True)
    C=Z@Z.T
    same=study[:,None]==study[None,:]
    Cin=np.where(same&~np.eye(len(study),dtype=bool),C,-1)
    Cx=np.where(same,-1,C)
    calib.append((idx.organism[mem[0]],len(study),np.round(np.percentile(Cin.max(1)[Cin.max(1)>-1],[5,50,95,99.9]),5),np.round(np.percentile(Cx.max(1),[5,50,95,99,99.9]),5)))
    for i,j in np.argwhere(np.triu(Cx>=0.99,1)):
        d=np.abs(X[i]-X[j])
        rows.append((idx.organism[mem[0]],study[i],names[i],study[j],names[j],round(float(Cx[i,j]),5),round(float(np.median(d)),4),round(float(np.mean(d==0)),3),len(study)))
df=pd.DataFrame(rows,columns=['organism','studyA','sampleA','studyB','sampleB','r','median_abs_diff_log2','frac_identical_values','n_samples_in_platform_group'])
df.to_csv(OUT+'d_array_pairs_r99.tsv',sep='\t',index=False)
print("pairs r>=0.99:",len(df),"study pairs",len(df.groupby(['studyA','studyB'])))
for c in calib: print("CALIB",c)
