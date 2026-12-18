import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
c=load_counts(580); c.columns=[short(x) for x in c.columns]; a=c.loc["ENSMUSG00000040752"]
print("580 Myh6 raw: FY7",a["RRRM2_HRT_FLT_ISS-T_YNG_FY7"],"median others",a.drop("RRRM2_HRT_FLT_ISS-T_YNG_FY7").median(),"min others",a.drop("RRRM2_HRT_FLT_ISS-T_YNG_FY7").min())
c=load_counts(274); c.columns=[short(x) for x in c.columns]; a=c.loc["ENSMUSG00000029368"]; print("274 Alb raw: M63",a["SLS_WCar_CryoC_FirstSet_Rep3_M63"],"M41",a["SLS_WCar_CryoC_ThirdSet_Rep2_M41"],"others (excl both) max",a.drop(["SLS_WCar_CryoC_FirstSet_Rep3_M63","SLS_WCar_CryoC_ThirdSet_Rep2_M41"]).max(),"median",a.median())
c=load_counts(759); c.columns=[short(x) for x in c.columns]; 
for g,i in [("Acta1","ENSMUSG00000031972"),("Myh13","ENSMUSG00000060180"),("Mbp","ENSMUSG00000041607")]:
    if i in c.index: a=c.loc[i]; print("759",g,"median raw",a.median(),"min",a.min(),"max",a.max())
