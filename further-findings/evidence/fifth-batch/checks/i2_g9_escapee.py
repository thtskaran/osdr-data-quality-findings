import pandas as pd, numpy as np
CK="fifth-batch/checks/"
A=pd.read_csv(CK+"i1_rr6_sex_markers.csv",index_col=0)
print("Escapee (Kdm6a+Kdm5c+Eif2s3x+Ddx3x) CPM of LAR-G9 against the other samples of the same study (median, 5th-95th pct) and its percentile; Xist rank")
for (s,t),d in A.groupby(["study","tissue"]):
    g=[c for c in d.index if c.endswith("LAR_Rep7_G9") or c.endswith("LAR_Rep8_G9")][0]; o=d.drop(index=g)
    pct=(o.escapee_cpm<d.loc[g,"escapee_cpm"]).mean()*100
    print(s,t,"G9-LAR %.0f | others median %.0f (p5 %.0f, p95 %.0f) | percentile %.0f | Xist G9 %.2f vs others min %.1f median %.0f"%(d.loc[g,"escapee_cpm"],o.escapee_cpm.median(),o.escapee_cpm.quantile(.05),o.escapee_cpm.quantile(.95),pct,d.loc[g,"xist_cpm"],o.xist_cpm.min(),o.xist_cpm.median()))
