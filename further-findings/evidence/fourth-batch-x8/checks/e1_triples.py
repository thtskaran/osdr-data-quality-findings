import pandas as pd, numpy as np, itertools
R="data/OSD-61/"
d=pd.read_csv(R+"GLDS-61_array_normalized_expression_probeset_GLmicroarray.csv",low_memory=False)
cols=[c for c in d.columns if c.startswith("Mmus")]
runs=pd.read_csv(R+"GLDS-61_array_microarray_v0_runsheet.csv")
f={r["Sample Name"]:r["Array Data File Name"].replace("GLDS-61_microarray_","").replace("_tail.CEL","") for _,r in runs.iterrows()}
X=d[cols].astype(float); X.columns=[f[c] for c in cols]
v=X.var(axis=1).sort_values(ascending=False).index[:2000]
C=X.loc[v].corr()
def score(t): return np.mean([C.loc[a,b] for a,b in itertools.combinations(t,2)])
files=list(X.columns); trip=list(itertools.combinations(files,3))
sc=sorted(((score(t),t) for t in trip),reverse=True)
print("mean within-triple r (top 2000 variable probesets) for all 20 triples of the 6 arrays, best first:")
for s,t in sc[:5]: print(" %.3f"%s,t)
print(" ...");
for s,t in sc[-2:]: print(" %.3f"%s,t)
print("triple of arrays named Flight_*:",round(score(["Flight_t1","Flight_t2","Flight_t3"]),3),"  rank",[t for s,t in sc].index(tuple(sorted(["Flight_t1","Flight_t2","Flight_t3"],key=files.index))) +1,"of 20")
nasa_flight=[f[c] for c in cols[:3]]; nasa_ground=[f[c] for c in cols[3:]]
print("NASA's 'Space Flight' group arrays",nasa_flight,round(score(nasa_flight),3),"; NASA's 'Ground Control' group",nasa_ground,round(score(nasa_ground),3))
y=d[d.SYMBOL=="Ddx3y"][cols].astype(float).mean(); y.index=[f[c] for c in cols]
print("\nDdx3y (Y-linked, all six mice male) mean log2 over 3 probesets, by array file:\n",y.sort_values().round(2).to_string())
