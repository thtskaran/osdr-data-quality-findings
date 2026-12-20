import pandas as pd, numpy as np
R="data/OSD-61/"
d=pd.read_csv(R+"GLDS-61_array_normalized_expression_probeset_GLmicroarray.csv",low_memory=False)
cols=[c for c in d.columns if c.startswith("Mmus")]
short={c:c.replace("Mmus_C57-10J_SKN_","") for c in cols}
runs=pd.read_csv(R+"GLDS-61_array_microarray_v0_runsheet.csv")
fmap={r["Sample Name"]:r["Array Data File Name"].replace("GLDS-61_microarray_","").replace("_tail.CEL","") for _,r in runs.iterrows()}
pd.set_option("display.width",250)
X=d[cols].astype(float); 
print("NASA column -> attached file:",{short[c]:fmap[c] for c in cols})
print("\nPtn, Xist, Ddx3y, Kdm5d, Eif2s3y, Uty rows (all probesets):")
sel=d[d.SYMBOL.isin(["Ptn","Xist","Ddx3y","Kdm5d","Eif2s3y","Uty","Bglap","Bglap2","Bglap3"])]
print(pd.concat([sel[["SYMBOL","ProbesetID"]],sel[cols].rename(columns=short).round(2)],axis=1).to_string())
print("\ncolumn Pearson correlation on all probesets, columns labelled by attached file")
C=X.corr(); C.index=[fmap[c] for c in cols]; C.columns=[fmap[c] for c in cols]
print(C.round(4).to_string())
# hierarchical: 1-r
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
from scipy.spatial.distance import squareform
D=1-C.values; np.fill_diagonal(D,0)
Z=linkage(squareform(D),"average")
print("\nlinkage:\n",Z.round(4))
print("order labels:",list(C.index))
# top variable genes cluster
v=X.var(axis=1).sort_values(ascending=False).index[:2000]
C2=X.loc[v].corr(); C2.index=C.index; C2.columns=C.columns
print("\ncorrelation on top2000 variable probesets");print(C2.round(3).to_string())
