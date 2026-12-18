"""Raw-count evidence for each named claim sample (X2-A..D)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
pd.set_option("display.width",250); pd.set_option("display.max_rows",500)
LIV=["Alb","Apoa1","Apoa2","Apoc3","Ttr","Fgb","Serpina1a"]
MUS=["Acta1","Ckm","Mylpf","Myh4","Myh1","Tnnt3","Myl1"]
HRT=["Myh6","Nppa","Tnnt2","Myl7","Nppb"]
LNG=["Sftpc","Sftpb","Sftpa1","Ager","Napsa"]
LYM=["Cd79a","Igkc","Ptprc","Cd3e","Ighm"]
FAT=["Adipoq","Cidec","Plin1","Cfd","Lep"]
BLD=["Hba-a1","Hba-a2","Hbb-bt","Hbb-b1|Hbb-bs","Alas2","Slc4a1"]
jobs=[("X2-A",248,["LNG_FLT_ISS-T_Rep3_F3"],LIV+LNG),
      ("X2-A",248,["LNG_GC_ISS-T_Rep6_G6"],LNG+LYM+FAT),
      ("X2-A",248,["LNG_GC_ISS-T_Rep9_G9"],MUS+LNG),
      ("X2-B",379,["RR8_LVR_FLT_ISS-T_OLD_FI16","RR8_LVR_FLT_ISS-T_OLD_FI17","RR8_LVR_VIV_ISS-T_OLD_VI14"],MUS+LIV[:2]),
      ("X2-B",245,["LVR_BSL_ISS-T_Rep9_B8"],MUS+LIV[:2]),
      ("X2-B",236,["Quad_Euth_I_RNAlat_Rep2_M2"],LIV+MUS[:3]),
      ("X2-C",274,["SLS_WCar_CryoC_FirstSet_Rep3_M63","SLS_WCar_CryoC_ThirdSet_Rep2_M41"],LIV+MUS[:3]),
      ("X2-C",274,["SLS_WCar_DI_CTRLSet_Rep1_M34"],HRT+MUS[:3]),
      ("X2-D",580,["RRRM2_HRT_FLT_ISS-T_YNG_FY7"],BLD+HRT),
]
out=[]
for cid,osd,ss,genes in jobs:
    if osd==236 and True:
        pass
    d=evidence(osd,ss,genes); d.insert(0,"claim",cid); out.append(d)
    print(f"\n##### {cid} OSD-{osd}")
    print(d.drop(columns=["claim","osd","n_total"]).round(1).to_string(index=False))
pd.concat(out).to_csv(f"{OUT}/out/evidence_named_samples.csv",index=False)
