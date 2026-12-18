"""Per-sample panel CPM (sum of CPM of unmistakable tissue-defining genes), no mixture model.
Writes out/panels_<osd>.csv with per-sample panel sums and per-panel study median / range."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
allg=sorted({g for v in PANELS.values() for g in v}|{"Myh13","Myh3","Myh7","Tnnt1","Gfap","Aqp4","Hbb-y"})
res={}
for osd in [248,379,245,236,274,580,759,244,515,576]:
    m=marker_cpm(osd,allg)
    m.index=[short(i) for i in m.index]
    m.to_csv(f"{OUT}/out/markercpm_{osd}.csv")
    P=pd.DataFrame({k:m[[g for g in v if g in m.columns]].sum(axis=1) for k,v in PANELS.items()})
    P.to_csv(f"{OUT}/out/panels_{osd}.csv")
    print(f"\n=== OSD-{osd} n={len(P)}  missing markers: {[g for g in allg if g not in m.columns]}")
    print("median:",P.median().round(0).to_dict())
    print("min   :",P.min().round(0).to_dict())
    print("max   :",P.max().round(0).to_dict())
