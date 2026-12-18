import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
for osd in (244,515,576):
    c=load_counts(osd,"RSEM"); st=pd.read_csv(dpath(osd,"*SampleTable*GLbulkRNAseq.csv"),index_col=0)["condition"]
    rs=pd.read_csv(dpath(osd,"*runsheet.csv"))
    print(osd,"counts cols",c.shape[1],"sampletable",len(st),"runsheet rows",len(rs))
    print("  in counts not in sampletable:",[short(x) for x in c.columns if x not in st.index])
    print("  in sampletable not in counts:",[x for x in st.index if x not in c.columns])
    print("  groups:",st.groupby(st).size().to_dict())
    nd=pd.read_csv(dpath(osd,"*Normalized_Counts_GLbulkRNAseq.csv"),index_col=0,nrows=3); print("  normalized cols",nd.shape[1])
    print("  runsheet cols:",[x for x in rs.columns if 'Factor' in x or 'Tech' in x or 'Original' in x])
