import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
s=load_symbols()
inv={v:k for k,v in s.items()}
for g in ["Alb","Sftpc","Acta1","Ckm","Myh6","Rag1","Ms4a1","Hbb-b1|Hbb-bs","Myh13","Mbp","Myh4","Adipoq","Igkc"]: print(g,inv.get(g))
c=load_counts(248); c.columns=[short(x) for x in c.columns]
print("248 Alb raw: median",c.loc[inv["Alb"]].median(),"F3",c.loc[inv["Alb"],"LNG_FLT_ISS-T_Rep3_F3"],"Sftpc median",c.loc[inv["Sftpc"]].median(),"G4",c.loc[inv["Sftpc"],"LNG_GC_ISS-T_Rep4_G4"],"min",c.loc[inv["Sftpc"]].min(), "n",c.shape[1])
