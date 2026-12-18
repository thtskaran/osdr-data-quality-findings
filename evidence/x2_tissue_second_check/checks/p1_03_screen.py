"""Blind screen: for every study print samples whose non-native panel sums are far above study median."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
allg=sorted({g for v in PANELS.values() for g in v}|{"Myh13","Myh3","Myh7","Tnnt1","Gfap","Aqp4"})
for osd in [248,379,245,236,274,580,759]:
    m=marker_cpm(osd,allg); m.index=[short(i) for i in m.index]
    P=pd.DataFrame({k:m[[g for g in v if g in m.columns]].sum(axis=1) for k,v in PANELS.items()})
    P.to_csv(f"{OUT}/out/panels_{osd}.csv")
    L=np.log2(P+10)
    med=L.median(); mad=(L-med).abs().median()*1.4826+0.3
    Z=(L-med)/mad
    flag=Z[(Z>4)].dropna(how="all")
    print(f"\n=== OSD-{osd} n={len(P)}")
    for s in flag.index:
        bits=[f"{k}: {P.loc[s,k]:.0f} (med {P[k].median():.0f}, z={Z.loc[s,k]:.1f})" for k in P.columns if Z.loc[s,k]>4]
        print(" ",s,"|"," ; ".join(bits))
