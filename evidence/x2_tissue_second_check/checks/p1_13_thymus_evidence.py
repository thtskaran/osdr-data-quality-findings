import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",500)
G=["Rag1","Dntt","Ptcra","Cd8b1","Cd4","Cd3e","Cd79a","Ms4a1","Igkc","Adipoq","Plin1","Acta1","Ckm","Hba-a1","Hbb-bt","Sftpc","Alb","Myh6"]
tabs=[]
for osd,ss in [(244,["TMS_BSL_LAR_Rep4_B4","TMS_FLT_LAR_Rep3_F4","TMS_FLT_LAR_Rep7_F8","TMS_BSL_ISS-T_Rep2_B2","TMS_FLT_ISS-T_Rep8_F8","TMS_GC_ISS-T_Rep4_G4"]),
               (515,["RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9","RR23_TMS_GC_G7","RR23_TMS_VIV_V9"])]:
    d=evidence(osd,ss,G); tabs.append(d)
    w=d.pivot(index="gene",columns="sample",values="raw").loc[G]
    print(f"\n### OSD-{osd}: RAW RSEM counts (library sizes: {d.groupby('sample').lib_total.first().round(-5).astype(int).to_dict()})")
    d0=d.drop_duplicates("gene").set_index("gene").loc[G]
    w["study_median_cpm"]=d0.others_median_cpm; w["study_max_cpm"]=d0.others_max_cpm
    print(w.round(1).to_string())
pd.concat(tabs).to_csv(f"{OUT}/out/evidence_thymus_named.csv",index=False)
