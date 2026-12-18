# Independent anchor for the flight/ground orientation of OSD-217: flight-vs-ground log2FC in other NASA datasets of the same
# lab/hardware:  OSD-281 (WS roots, same SpaceX-5 flight, 4 d and 8 d, Veggie vs ISSES) and OSD-427 (Col-0 leaves and roots, SpaceX-10).
# Then correlate with the two within-organ contrasts of OSD-217 under each possible assignment.
import pandas as pd, numpy as np
from scipy import stats
from scipy.special import digamma, polygamma
from scipy.optimize import brentq
def ebayes(lc,x,y):
    X=lc[x]; Y=lc[y]; n1,n2=X.shape[1],Y.shape[1]; df=n1+n2-2
    s2=(((X.sub(X.mean(axis=1),axis=0))**2).sum(axis=1)+((Y.sub(Y.mean(axis=1),axis=0))**2).sum(axis=1))/df; s2=s2.clip(lower=1e-6)
    e=np.log(s2)-digamma(df/2)+np.log(df/2); evar=e.var()-polygamma(1,df/2)
    d0=2*brentq(lambda z: polygamma(1,z)-evar,1e-3,1e4) if evar>polygamma(1,1e4) else 1e4
    s02=np.exp(e.mean()+digamma(d0/2)-np.log(d0/2)); s2t=(d0*s02+df*s2)/(d0+df)
    lfc=X.mean(axis=1)-Y.mean(axis=1); t=lfc/np.sqrt(s2t*(1/n1+1/n2)); p=2*stats.t.sf(t.abs(),d0+df)
    return pd.DataFrame({'lfc':lfc,'t':t,'p':p})
def logcpm(cnt):
    cpm=cnt/cnt.sum()*1e6; keep=(cpm>1).sum(axis=1)>=3; return np.log2(cpm+1)[keep]
# --- OSD-217
raw=pd.read_csv('data/OSD-217/GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0); lc=logcpm(raw)
A=['Atha_Ws_root_FLT_Rep%d'%i for i in (1,2,3)]; B=['Atha_Ws_leaf_FLT_Rep%d'%i for i in (1,2,3)]
C=['Atha_Ws_root_GC_Rep%d'%i for i in (1,2,3)]; D=['Atha_Ws_leaf_GC_Rep%d'%i for i in (1,2,3)]
leafBA=ebayes(lc,B,A)   # B - A  (leaf-type groups)
rootDC=ebayes(lc,D,C)   # D - C  (root-type groups)
# --- OSD-281 WS roots
c=pd.read_csv('data/OSD-281/GLDS-281_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0); lc2=logcpm(c)
st=pd.read_csv('data/OSD-281/GLDS-281_rna_seq_SampleTable_GLbulkRNAseq.csv',index_col=0).iloc[:,0]
print(st.value_counts().to_string())
def grp(sub): return [i for i,v in st.items() if all(s in v for s in sub)]
res={}
for age in ('4.day','8.day'):
    f=grp(['WS',age,'Space.Flight']); g=grp(['WS',age,'Ground.Control']); print(age,len(f),len(g))
    res['WS root %s FLT-GC (OSD-281)'%age]=ebayes(lc2,f,g)
# --- OSD-427 Col-0 WT leaf and root
c=pd.read_csv('data/OSD-427/GLDS-427_rna_seq_STAR_Unnormalized_Counts.csv',index_col=0); lc3=logcpm(c)
st=pd.read_csv('data/OSD-427/GLDS-427_rna_seq_SampleTable.csv',index_col=0).iloc[:,0]
for org in ('leaf','root'):
    f=[i for i,v in st.items() if 'Wild.Type' in v and 'Space.Flight' in v and v.endswith(org)]; g=[i for i,v in st.items() if 'Wild.Type' in v and 'Ground.control' in v and v.endswith(org)]
    print(org,len(f),len(g)); res['Col-0 %s FLT-GC (OSD-427)'%org]=ebayes(lc3,f,g)
print('\nSpearman correlation (all shared genes) of log2FC; positive means same direction as flight-minus-ground')
print('rows: OSD-217 contrast; columns: reference flight-minus-ground contrast')
tab={}
for nm,cont in {'217 leaf-type B-A (claim: FLT - GC)':leafBA,'217 root-type D-C (claim: FLT - GC)':rootDC}.items():
    tab[nm]={}
    for rn,r in res.items():
        ii=cont.index.intersection(r.index); tab[nm][rn]=round(stats.spearmanr(cont.loc[ii,'t'],r.loc[ii,'t'])[0],3)
print(pd.DataFrame(tab).T.to_string())
# restrict to genes with some signal in the reference (|t|>3)
print('\nSame, restricted to genes with |t|>3 in the reference dataset (n genes shown in brackets)')
for nm,cont in {'217 leaf-type B-A':leafBA,'217 root-type D-C':rootDC}.items():
    for rn,r in res.items():
        ii=[g for g in cont.index.intersection(r.index) if abs(r.loc[g,'t'])>3]
        if len(ii)>=15: print(f'  {nm} vs {rn}: rho={stats.spearmanr(cont.loc[ii,"t"],r.loc[ii,"t"])[0]:.3f}  sign agreement={np.mean(np.sign(cont.loc[ii,"lfc"])==np.sign(r.loc[ii,"lfc"])):.3f} [{len(ii)}]')
