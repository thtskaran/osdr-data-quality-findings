import pandas as pd, numpy as np, gzip
E="downloads/"
R="data/OSD-455/"
def raw(g):
    with gzip.open(E+f"GSM{g}.raw.gz","rt") as f: lines=f.read().split("\n")
    i=[k for k,l in enumerate(lines) if l.startswith("TYPE")][-1]
    # FEATURES table: header row starts with FEATURES
    h=[k for k,l in enumerate(lines) if l.startswith("FEATURES")][0]
    cols=lines[h].split("\t"); rows=[l.split("\t") for l in lines[h+1:] if l.startswith("DATA")]
    d=pd.DataFrame(rows,columns=cols)
    d["ProbeName"]=d.ProbeName; v=pd.to_numeric(d.gProcessedSignal,errors="coerce")
    return pd.Series(np.log2(v.clip(lower=1)).values,index=d.ProbeName).groupby(level=0).mean()
t=pd.read_csv(R+"GLDS-455_array_normalized_expression_GLmicroarray.csv",usecols=["ProbeName","GSM3537692","GSM3537693","GSM3537707","GSM3537708"],low_memory=False).drop_duplicates("ProbeName").set_index("ProbeName")
raws={g:raw(g) for g in [3537692,3537693,3537707,3537708]}
print("raw files identical content?")
a=pd.concat(raws,axis=1)
for x,y in [(3537692,3537693),(3537707,3537708)]:
    m=a[[x,y]].dropna(); print(f"  GSM{x} vs GSM{y} raw log2 gProcessedSignal: pearson r={m.corr().iloc[0,1]:.5f}, identical values frac={np.mean(m[x]==m[y]):.4f}, n probes={len(m)}")
print("\nSpearman: NASA processed column (rows) vs raw GEO file of each GSM (columns)")
res=pd.DataFrame({f"raw_{g}":{c:t[c].corr(a[g].reindex(t.index),method="spearman") for c in t.columns} for g in raws}).round(4)
print(res)
