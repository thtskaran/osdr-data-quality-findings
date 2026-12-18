import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
c=load_counts(244); c.columns=[short(x) for x in c.columns]
for g,i in [("Rag1","ENSMUSG00000061311"),("Myh6","ENSMUSG00000040752")]:
    a=c.loc[i]; print("244",g,"raw median",a.median(),"p10",a.quantile(.1),"min",a.min(),"max",a.max())
print("244 Myh6 B4 raw",c.loc["ENSMUSG00000040752","TMS_BSL_LAR_Rep4_B4"], "Myh6 raw median excluding 10 T1:")
