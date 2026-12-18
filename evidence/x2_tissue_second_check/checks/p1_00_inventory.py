import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
for osd in [248,379,245,236,274,580,759,244,515,576]:
    for kind in ["RSEM","STAR"]:
        try:
            c=load_counts(osd,kind)
        except Exception as e:
            print(osd,kind,"ERR",e); continue
        print(osd,kind,c.shape, "first cols:",[short(x) for x in c.columns[:2]])
    s=load_symbols(osd); print("  symbols",len(s), s.head(2).to_dict())
