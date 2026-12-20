# N01: does MHU1_MG6 (GSM6594654, "MG_6") behave like a microgravity (MG) plasma cfRNA sample or like a 1G sample?
import pandas as pd, numpy as np, re, itertools, warnings
warnings.filterwarnings('ignore')
f='data/OSD-532/GLDS-532_rna-seq_GSE213808_TGB_022_3group_N6_totalcount_quantilenormalized.xlsx'
x=pd.read_excel(f); print(list(x.columns))
pat=re.compile(r'^(AG|MG|GC) - TGB_022_(\d+) \(GE\) - Normalized expression values')
cand=[c for c in x.columns if pat.search(str(c))]
print('candidate columns',cand)
def tag(c):
    m=pat.search(str(c)); g=m.group(1); n=int(m.group(2)); base={'AG':0,'MG':6,'GC':12}[g]; return g+str(n-base)
# prefer quantile-normalised columns if both kinds
q=cand
use=cand
cols={tag(c):c for c in use}
print('using',cols)
M=x[[cols[k] for k in sorted(cols)]].astype(float); M.columns=sorted(cols)
M=M[(M>0).sum(axis=1)>=12]
L=np.log2(M+1)
print(L.shape,'genes expressed in >=12 samples')
grp={k:k[:2] for k in L.columns}
def loo(sample,labels,topn=500):
    # leave sample out; t-stat per gene between the classes; nearest-centroid on top genes
    others=[c for c in L.columns if c!=sample]
    cl=sorted(set(labels[c] for c in others))
    A=L[[c for c in others if labels[c]==cl[0]]];B=L[[c for c in others if labels[c]==cl[1]]]
    t=(A.mean(axis=1)-B.mean(axis=1))/np.sqrt(A.var(axis=1,ddof=1)/A.shape[1]+B.var(axis=1,ddof=1)/B.shape[1]+1e-9)
    top=t.abs().sort_values(ascending=False).index[:topn]
    ca=A.loc[top].mean(axis=1);cb=B.loc[top].mean(axis=1)
    v=L.loc[top,sample]
    ra=np.corrcoef(v,ca)[0,1];rb=np.corrcoef(v,cb)[0,1]
    return cl,ra,rb
# 1) positive/negative control: every sample classified from the other 17 (MG vs AG vs GC pairwise), using the ORIGINAL GEO labels
print('\n== pairwise leave-one-out, GEO labels (MG_1..6 = Microgravity). r to class A vs class B')
for a,b in (('MG','AG'),('MG','GC'),('AG','GC')):
    sub=[c for c in L.columns if grp[c] in (a,b)]
    ok=0;rows=[]
    for s in sub:
        Ls=L
        others=[c for c in sub if c!=s]
        A=L[[c for c in others if grp[c]==a]];B=L[[c for c in others if grp[c]==b]]
        t=(A.mean(axis=1)-B.mean(axis=1))/np.sqrt(A.var(axis=1,ddof=1)/A.shape[1]+B.var(axis=1,ddof=1)/B.shape[1]+1e-9)
        top=t.abs().sort_values(ascending=False).index[:500]
        ra=np.corrcoef(L.loc[top,s],A.loc[top].mean(axis=1))[0,1];rb=np.corrcoef(L.loc[top,s],B.loc[top].mean(axis=1))[0,1]
        pred=a if ra>rb else b; ok+= (pred==grp[s]); rows.append((s,round(ra,3),round(rb,3),pred))
    print(a,'vs',b,'LOO accuracy',ok,'/',len(sub))
    for r in rows:
        if r[0]=='MG6' or r[3]!=grp[r[0]]: print('   ',r)
# 2) MG6 specifically: MG-vs-AG axis and MG-vs-GC axis, trained on the other five MGs
print('\n== MG6 left out, trained on the remaining samples')
for a,b in (('MG','AG'),('MG','GC')):
    sub=[c for c in L.columns if grp[c] in (a,b) and c!='MG6']
    A=L[[c for c in sub if grp[c]==a]];B=L[[c for c in sub if grp[c]==b]]
    t=(A.mean(axis=1)-B.mean(axis=1))/np.sqrt(A.var(axis=1,ddof=1)/A.shape[1]+B.var(axis=1,ddof=1)/B.shape[1]+1e-9)
    top=t.abs().sort_values(ascending=False).index[:500]
    print(a,'vs',b,': MG6 r to MG centroid',round(np.corrcoef(L.loc[top,'MG6'],A.loc[top].mean(axis=1))[0,1],3),' r to',b,'centroid',round(np.corrcoef(L.loc[top,'MG6'],B.loc[top].mean(axis=1))[0,1],3))
# 3) also treat MG6 as 1G-on-Earth label: is it closer to GC than MG1-5 are?
print('\n== PCA (all genes, centred) coordinates')
Z=L.sub(L.mean(axis=1),axis=0); u,sv,vt=np.linalg.svd(Z.values,full_matrices=False)
pc=pd.DataFrame(vt[:3].T*sv[:3],index=L.columns,columns=['PC1','PC2','PC3']).round(2)
print(pc.to_string())
