import pandas as pd, numpy as np
p="downloads/GSE272168_lv_raw_counts_matrix.tsv.gz"
C=pd.read_csv(p,sep="\t",index_col=0)
ids={"Xist":"ENSMUSG00000086503","Ddx3y":"ENSMUSG00000069045","Eif2s3y":"ENSMUSG00000069049","Kdm5d":"ENSMUSG00000056673","Uty":"ENSMUSG00000068457"}
print(C.shape, [ (k,v in C.index) for k,v in ids.items()])
cpm=C/C.sum()*1e6
t=pd.DataFrame({k:cpm.loc[v] for k,v in ids.items() if v in C.index}); t["total"]=C.sum()
F_=[c for c in C.columns if c.startswith("F")]; M_=[c for c in C.columns if c.startswith("M")]
print("F38:"); print(t.loc["F38"].round(2).to_string())
print("Females (n=%d) with Xist cpm<5:"%len(F_), [c for c in F_ if t.loc[c,"Xist"]<5])
print("Males with Xist>5:",[c for c in M_ if t.loc[c,"Xist"]>5], "Males with Ddx3y<5:",[c for c in M_ if t.loc[c,"Ddx3y"]<5])
print("Females with any Y>0.5 cpm:",[c for c in F_ if (t.loc[c,["Ddx3y","Eif2s3y","Kdm5d","Uty"]]>0.5).any()])
print("Xist female median %.1f min %.1f; Ddx3y male median %.1f"%(t.loc[F_,"Xist"].median(),t.loc[[c for c in F_ if c!="F38"],"Xist"].min(),t.loc[M_,"Ddx3y"].median()))
print("raw counts F38: Xist",int(C.loc[ids["Xist"],"F38"]),"Ddx3y",int(C.loc[ids["Ddx3y"],"F38"]),"library total",int(C["F38"].sum()))
