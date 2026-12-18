# Do the 12 RNA-seq samples of OSD-217 correspond to samples of OSD-218? (they share raw FASTQ file names and byte sizes)
import numpy as np,pandas as pd,glob
D='external/verification/v5_duplicates/panels/'
idx=pd.read_csv(D+'rna_index.tsv',sep='\t')
def load(s):
    r=idx[idx.study==s].iloc[0];t=dict(np.load(D+r.npz,allow_pickle=True));return t
a,b=load('OSD-217'),load('OSD-218')
print(a['samples'][:12],len(a['samples']),len(a['genes']),b['samples'][:3],len(b['genes']))
g=sorted(set(a['genes'])&set(b['genes']));print("common panel genes",len(g))
ia={x:i for i,x in enumerate(a['genes'])};ib={x:i for i,x in enumerate(b['genes'])}
A=np.array([a['X'][ia[x]] for x in g]);B=np.array([b['X'][ib[x]] for x in g])
La=np.log2(A/a['tot']*1e6+1);Lb=np.log2(B/b['tot']*1e6+1)
C=np.corrcoef(La.T,Lb.T)[:La.shape[1],La.shape[1]:]
for i,s in enumerate(a['samples']):
    j=C[i].argmax();print(s,'best 218 match',b['samples'][j],round(C[i,j],4),'second',round(np.sort(C[i])[-2],4),'| total reads',int(a['tot'][i]),int(b['tot'][j]))
