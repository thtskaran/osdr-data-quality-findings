import pandas as pd, numpy as np, gzip, io
R="data/OSD-29/"
X="downloads/sm.gz"
lines=gzip.open(X,"rt").read().split("\n")
i=lines.index("!series_matrix_table_begin"); j=lines.index("!series_matrix_table_end")
g=pd.read_csv(io.StringIO("\n".join(lines[i+1:j])),sep="\t",index_col=0); g.columns=[c.strip('"') for c in g.columns]; g.index=[str(x).strip('"') for x in g.index]
d=pd.read_csv(R+"GLDS-29_array_normalized_expression_probeset_GLmicroarray.csv",low_memory=False)
d["ProbesetID"]=d.ProbesetID.astype(str)
d=d.drop_duplicates("ProbesetID").set_index("ProbesetID")
cols=[c for c in d.columns if c.startswith("Mmus")]
com=d.index.intersection(g.index); print("common probesets",len(com), "geo",g.shape)
A=d.loc[com,cols].astype(float); B=g.loc[com].astype(float)
C=pd.DataFrame({c:{s:pd.Series(A[c].values).corr(pd.Series(B[s].values),method="spearman") for s in B.columns} for c in cols}).T
C.columns=[x for x in C.columns]
pd.set_option("display.width",250)
print(B.iloc[:3,:3]); print(A.iloc[:3,:3]); print(C.round(3).to_string())
print("\nbest GSM for each NASA column:")
runs=pd.read_csv(R+"GLDS-29_array_microarray_v0_runsheet.csv")
for c in cols:
    best=C.loc[c].idxmax(); srt=C.loc[c].sort_values(ascending=False)
    att=runs.loc[runs["Sample Name"]==c,"Array Data File Name"].iloc[0]
    src=runs.loc[runs["Sample Name"]==c,"Source Name"].iloc[0]
    print(c,"best=",best,round(srt.iloc[0],4),"second",srt.index[1],round(srt.iloc[1],4),"| sample-table GSM:",src,"| attached file:",att)
