import sys; sys.path.insert(0,"fifth-batch/checks")
from common import *
study,prefix,tag=sys.argv[1:4]
OUT="fifth-batch/checks/"
C,sm,out,present=shares(study,prefix)
print("genes",C.shape, {k:len(v) for k,v in present.items()})
print({k:v for k,v in present.items()})
for k in SETS: out["flag_"+k]=flag(out[k])
for k in SETS: print(k,"median %.5f"%out[k].median(),"flagged",int(out["flag_"+k].sum()))
out.to_csv(OUT+f"a1_shares_{tag}.csv")
print(out[out.flag_muscle].sort_values("muscle",ascending=False).round(4).to_string())
