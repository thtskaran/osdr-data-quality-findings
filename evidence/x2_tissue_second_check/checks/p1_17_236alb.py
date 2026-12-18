import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
c=load_counts(236); c.columns=[short(x) for x in c.columns]
a=c.loc["ENSMUSG00000029368"]; print("236 Alb raw: M2",a["Quad_Euth_I_RNAlat_Rep2_M2"],"median others",a.drop("Quad_Euth_I_RNAlat_Rep2_M2").median(),"max others",a.drop("Quad_Euth_I_RNAlat_Rep2_M2").max())
c=load_counts(379); c.columns=[short(x) for x in c.columns]; a=c.loc["ENSMUSG00000031972"]; print("379 Acta1 raw median",a.median(),"FI16",a["RR8_LVR_FLT_ISS-T_OLD_FI16"])
