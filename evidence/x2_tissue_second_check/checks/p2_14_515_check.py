import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
f=dpath(515,"*Normalized_Counts_GLbulkRNAseq.csv"); n=pd.read_csv(f,index_col=0)
sym=load_symbols(); inv={v:k for k,v in sym.items()}
aff=["RR23_TMS_FLT_F7","RR23_TMS_FLT_F8","RR23_TMS_FLT_F9"]; oth=["RR23_TMS_FLT_F1","RR23_TMS_FLT_F3","RR23_TMS_FLT_F4","RR23_TMS_FLT_F5"]
print([c for c in aff+oth if c not in n.columns])
for g in ["Cdc6","Exo1","Hells","Hba-a1","Acta1"]:
    r=n.loc[inv[g]]; print(g,"NASA normalised counts: F7,F8,F9 =",[round(r[c],1) for c in aff],"| F1,F3,F4,F5 =",[round(r[c],1) for c in oth],"| ground median",round(r[[c for c in n.columns if "_GC_" in c]].median(),1))
