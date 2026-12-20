# S2: which labelling of the six MHU-2 flight thymus samples (NASA vs DDBJ BioSample titles) fits expression?
import pandas as pd, numpy as np, itertools
from scipy import stats
b="data/OSD-289/GLDS-289_rna_seq_"
v=pd.read_csv(b+"VST_Counts_GLbulkRNAseq.csv",index_col=0)
sym=pd.read_csv(b+"differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
v.columns=[c.replace("Mmus_C57-6J_TMS_","").replace("Mmus_C57-6CR_TMS_","") for c in v.columns]
print(list(v.columns))
# keep expressed genes: mean VST above lower quartile
v=v[v.mean(axis=1)>v.mean(axis=1).quantile(0.4)]
M1={"GC":["MHU1_GC_1G_Rep%d"%i for i in (1,2,3)],"NASA_1G":["MHU1_FLT_1G_Rep%d"%i for i in (1,2,3)],"NASA_uG":["MHU1_FLT_uG_Rep%d"%i for i in (1,2,3)]}
M2gc=["MHU2_GC_1G_Rep%d"%i for i in (1,2,3)]
A=["MHU2_FLT_1G_Rep%d"%i for i in (1,2,3)]  # NASA: 1G ; DDBJ titles: mg1-3 (SAMD00185347-49) = microgravity
B=["MHU2_FLT_uG_Rep%d"%i for i in (1,2,3)]  # NASA: uG ; DDBJ titles: ag1-3 (SAMD00185350-52) = artificial 1g
# --- positive control: MHU-1 (labels agree between NASA and DDBJ)
d1=v[M1["NASA_uG"]].mean(1)-v[M1["GC"]].mean(1)          # uG - GC in MHU-1
a1=v[M1["NASA_1G"]].mean(1)-v[M1["GC"]].mean(1)          # AG - GC in MHU-1
t1=stats.ttest_ind(v[M1["NASA_uG"]],v[M1["GC"]],axis=1).statistic
t1=pd.Series(t1,index=v.index)
print("MHU1 uG vs GC genes |t|>4:",(t1.abs()>4).sum(),"  AG vs GC:",(pd.Series(stats.ttest_ind(v[M1["NASA_1G"]],v[M1["GC"]],axis=1).statistic,index=v.index).abs()>4).sum())
sel=t1.abs()>4
print("selected",sel.sum())
def proj(cols_flt, cols_gc, w):
    d=v[cols_flt].mean(1)-v[cols_gc].mean(1)
    return float((d[sel]*w[sel]).sum()/np.sqrt((w[sel]**2).sum()))  # projection onto MHU1 uG-effect direction
w=d1
pA=proj(A,M2gc,w); pB=proj(B,M2gc,w)
print("projection onto MHU1 microgravity effect (higher = more MG-like): A (NASA 1G / DDBJ mg)=%.2f  B (NASA uG / DDBJ ag)=%.2f"%(pA,pB))
print("   MHU1 own: uG=%.2f AG=%.2f"%(proj(M1["NASA_uG"],M1["GC"],w),proj(M1["NASA_1G"],M1["GC"],w)))
# per-sample scores
for c in A+B+M2gc:
    print(c, round(float(((v[c]-v[M2gc].mean(1))[sel]*w[sel]).sum()/np.sqrt((w[sel]**2).sum())),2))
# permutation over the 20 ways to split the six flight samples 3/3
six=A+B
def score(S): return proj(S,M2gc,w)
obs=score(A)-score(B)
res=[]
for comb in itertools.combinations(six,3):
    rest=[x for x in six if x not in comb]
    res.append((score(list(comb))-score(rest),comb))
res.sort(key=lambda x:-x[0])
print("observed diff (A-B) = %.2f ; rank of A-vs-B among 20 splits by A-B (1=most extreme positive): %d ; of B-vs-A: %d"%(obs,[i for i,r in enumerate(res) if set(r[1])==set(A)][0]+1, [i for i,r in enumerate(res) if set(r[1])==set(B)][0]+1))
# a-priori marker panels from the paper (not from data): cell cycle/histone down in MG, partly rescued in AG; glucocorticoid response up in MG
cc=["Mki67","Top2a","Ccna2","Ccnb1","Ccnb2","Cdk1","Ccne2","Pcna","Mcm2","Mcm5","Cdc20","Plk1","Aurkb","Birc5","Ube2c","Cenpf","Kif11","Tyms","Rrm2","E2f1"]
gr=["Fkbp5","Tsc22d3","Ddit4","Sgk1","Zbtb16","Per1","Klf9","Cdkn1a","Bcl2l11","Gadd45b"]
hist=[g for g in sym.values if isinstance(g,str) and (g.startswith("Hist1h") or g.startswith("H2ac") or g.startswith("H2bc") or g.startswith("H3c") or g.startswith("H4c") or g.startswith("H1f"))]
def panel(names):
    ids=[e for e in v.index if sym.get(e) in names]
    return ids
def z(ids):
    x=v.loc[ids]; return ((x.sub(x.mean(1),axis=0)).div(x.std(1)+1e-9,axis=0)).mean(0)
for nm,pn in (("cellcycle",cc),("histone",hist),("glucocorticoid",gr)):
    ids=panel(pn); zz=z(ids)
    print(nm,len(ids),"genes; mean z per sample:")
    print("   MHU1 GC %.2f | AG %.2f | MG %.2f"%(zz[M1["GC"]].mean(),zz[M1["NASA_1G"]].mean(),zz[M1["NASA_uG"]].mean()))
    print("   MHU2 GC %.2f | A(NASA 1G / DDBJ mg) %.2f | B(NASA uG / DDBJ ag) %.2f"%(zz[M2gc].mean(),zz[A].mean(),zz[B].mean()), " per-sample A:",[round(x,2) for x in zz[A]]," B:",[round(x,2) for x in zz[B]])
