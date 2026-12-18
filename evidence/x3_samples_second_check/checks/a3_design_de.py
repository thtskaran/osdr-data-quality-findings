# Which libraries form which condition groups? Do the two "same-organ" groups differ (as two different treatments would)?
import pandas as pd, numpy as np, openpyxl
from scipy import stats
d='data/OSD-217/'
raw=pd.read_csv(d+'GLDS-217_rna_seq_Unnormalized_Counts.csv',index_col=0)
cpm=raw/raw.sum()*1e6; lc=np.log2(cpm+1)
keep=(cpm>1).sum(axis=1)>=3
# groups by expression-defined organ (from a1) and NASA label
A=['Atha_Ws_root_FLT_Rep%d'%i for i in (1,2,3)]   # leaf-like
B=['Atha_Ws_leaf_FLT_Rep%d'%i for i in (1,2,3)]   # leaf-like
C=['Atha_Ws_root_GC_Rep%d'%i for i in (1,2,3)]    # root-like
D=['Atha_Ws_leaf_GC_Rep%d'%i for i in (1,2,3)]    # root-like
from scipy.special import digamma, polygamma
from scipy.optimize import brentq
def de(x,y):
    # log2(CPM+1) values, two-group moderated t (limma-style empirical Bayes, implemented here)
    X=lc.loc[keep,x]; Y=lc.loc[keep,y]
    n1,n2=X.shape[1],Y.shape[1]; df=n1+n2-2
    s2=((X.sub(X.mean(axis=1),axis=0)**2).sum(axis=1)+(Y.sub(Y.mean(axis=1),axis=0)**2).sum(axis=1))/df
    s2=s2.clip(lower=1e-6)
    e=np.log(s2)-digamma(df/2)+np.log(df/2)
    evar=e.var()-polygamma(1,df/2)
    d0=2*brentq(lambda z: polygamma(1,z)-evar,1e-3,1e4) if evar>polygamma(1,1e4) else 1e4
    s02=np.exp(e.mean()+digamma(d0/2)-np.log(d0/2))
    s2t=(d0*s02+df*s2)/(d0+df)
    lfc=X.mean(axis=1)-Y.mean(axis=1)
    t=lfc/np.sqrt(s2t*(1/n1+1/n2)); p=2*stats.t.sf(t.abs(),d0+df)
    r=pd.DataFrame({'lfc':lfc,'p':p}).dropna()
    r['q']=stats.false_discovery_control(r.p.values)
    return r
res={}
for name,(x,y) in {'leaf-like: B(leaf_FLT label) - A(root_FLT label)':(B,A),'root-like: D(leaf_GC label) - C(root_GC label)':(D,C),
                   'control, leaf-like A vs root-like C':(A,C)}.items():
    r=de(x,y); res[name]=r
    print(name,'genes tested',len(r),'q<0.05 & |lfc|>1:',((r.q<0.05)&(r.lfc.abs()>1)).sum())
# permutation null: split the 6 leaf-like libs in 3+3 at random (20 splits/2=10 distinct) ; how many DEGs?
import itertools
L6=A+B; nul=[]
for comb in itertools.combinations(range(6),3):
    if 0 not in comb: continue
    x=[L6[i] for i in comb]; y=[L6[i] for i in range(6) if i not in comb]
    r=de(x,y); nul.append(((r.q<0.05)&(r.lfc.abs()>1)).sum())
print('leaf-like 6 libs, all 10 splits 3v3, DEG counts (the real split B/A is one of them):',sorted(nul))
R6=C+D; nul=[]
for comb in itertools.combinations(range(6),3):
    if 0 not in comb: continue
    x=[R6[i] for i in comb]; y=[R6[i] for i in range(6) if i not in comb]
    r=de(x,y); nul.append(((r.q<0.05)&(r.lfc.abs()>1)).sum())
print('root-like 6 libs, all 10 splits, DEG counts:',sorted(nul))
# Concordance of the two within-organ contrasts under each of 4 assignments of (which group is flight)
lf=res['leaf-like: B(leaf_FLT label) - A(root_FLT label)'].lfc; ro=res['root-like: D(leaf_GC label) - C(root_GC label)'].lfc
lq=res['leaf-like: B(leaf_FLT label) - A(root_FLT label)'].q; rq=res['root-like: D(leaf_GC label) - C(root_GC label)'].q
g=lf.index.intersection(ro.index)
print('\nspearman of the two within-organ log2FC (B-A vs D-C) over',len(g),'genes:',stats.spearmanr(lf[g],ro[g])[0].round(3))
sig=[x for x in g if lq[x]<0.05 and rq[x]<0.05 and abs(lf[x])>1 and abs(ro[x])>1]
print('genes significant in both:',len(sig),' same sign (B-A and D-C):',sum(np.sign(lf[x])==np.sign(ro[x]) for x in sig))
print('If flight = B and D (claim): shared genes move together => same sign above. If flight = B and C or A and D, signs flip.')
pd.DataFrame({'leaf_B_minus_A':lf[g],'root_D_minus_C':ro[g],'q_leaf':lq[g],'q_root':rq[g]}).to_csv('research_notes/NASA record verification/x3_samples_second_check/checks/a3_within_organ_lfc.csv')
# compare against authors' DEG lists
def rdx(f):
    ws=openpyxl.load_workbook(d+f,read_only=True).active; rows=list(ws.iter_rows(values_only=True)); return pd.DataFrame(rows[1:],columns=rows[0]).set_index('GeneID')
aL=rdx('GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx'); aR=rdx('GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx')
for nm,a,r in (('leaf',aL,res['leaf-like: B(leaf_FLT label) - A(root_FLT label)']),('root',aR,res['root-like: D(leaf_GC label) - C(root_GC label)'])):
    a=a.copy(); a['logFC']=a.logFC.astype(float)
    ii=a.index.intersection(r.index)
    # authors' logFC is GC vs FT? from table: AveCPM GC higher with negative logFC for HSP in leaf -> check sign empirically
    s=stats.spearmanr(a.loc[ii,'logFC'],r.loc[ii,'lfc'])
    print(nm,'authors DEGs',len(a),'in my tested set',len(ii),'spearman(authors logFC, my FT-label minus GC-label lfc)=',round(s[0],3),
          ' sign agreement',(np.sign(a.loc[ii,'logFC'])==np.sign(r.loc[ii,'lfc'])).mean().round(3))
