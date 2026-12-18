import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
s=load_symbols()
for pat in ["Hbb","Trf","Hba","Myh1","Myh13","Myh3","Myh4","Cd8b","Ighm","Igkc","Alb","Apo"]:
    print(pat,[x for x in s.values if x.startswith(pat)][:20])
