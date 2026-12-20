import pandas as pd, numpy as np
from scipy.stats import fisher_exact
CK="fifth-batch/checks/"
d=pd.read_csv(CK+"b1_sample_table_osd379.csv",index_col=0)
v=(d.cohort=="Vivarium Control|32|ISS-T")
print("Vivarium old carcass: flagged %d of %d; all others %d of %d; Fisher p = %.4f"%(d.flag[v].sum(),v.sum(),d.flag[~v].sum(),(~v).sum(),fisher_exact([[d.flag[v].sum(),v.sum()-d.flag[v].sum()],[d.flag[~v].sum(),(~v).sum()-d.flag[~v].sum()]])[1]))
print("members:",[ (i.split("_")[-1],bool(f),round(m,3)) for i,f,m in zip(d.index[v],d.flag[v],d.muscle[v])])
# tests per cell: 16 cells -> Bonferroni 16
print("Bonferroni (16 cells): p x 16 =",round(16*fisher_exact([[d.flag[v].sum(),v.sum()-d.flag[v].sum()],[d.flag[~v].sum(),(~v).sum()-d.flag[~v].sum()]])[1],3))
# severity: older animals
for thr in (0.1,0.5,1.0):
    f=d.muscle>thr; print("muscle >%.1f%%: n=%d; old %d, young %d; carcass(ISS-T) %d, live-return(LAR) %d; groups %s"%(thr,f.sum(),(f&(d.age=="32")).sum(),(f&(d.age!="32")).sum(),(f&(d.arm=="ISS-T")).sum(),(f&(d.arm=="LAR")).sum(),d.group[f].value_counts().to_dict()))
# animal-id number: do flagged numbers cluster?
d["num"]=d.index.str.extract(r"(\d+)$")[0].astype(int).values
print("flagged animal numbers:",sorted(d.num[d.flag].tolist()))
print("Quartiles of flagged vs rest, library prep date counts shown in b1 output (no association)")
