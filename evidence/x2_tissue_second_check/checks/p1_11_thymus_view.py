import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",200)
for osd in (244,515):
    m=marker_cpm(osd,sorted({g for v in PANELS.values() for g in v})); m.index=[short(i) for i in m.index]
    P=pd.DataFrame({k:m[[g for g in v if g in m.columns]].sum(axis=1) for k,v in PANELS.items()})
    P["total_nonthym"]=P[["liver","skmuscle","heart","lung","blood","fat"]].sum(axis=1)
    P=P.sort_values("thymocyte")
    print(f"\n=== OSD-{osd}"); print(P[["thymocyte","lymphoid","fat","skmuscle","heart","lung","liver","blood"]].round(0).astype(int).to_string())
