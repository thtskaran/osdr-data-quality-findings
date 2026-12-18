"""Significant-gene counts in NASA's published DE tables (no re-analysis) for the contrasts named in X2-G/H/I."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
for osd in (244,515,576,289,421):
    f=dpath(osd,"*differential_expression_GLbulkRNAseq.csv")
    d=pd.read_csv(f)
    con=pd.read_csv(dpath(osd,"*contrasts_GLbulkRNAseq.csv"),index_col=0)
    print(f"\n=== OSD-{osd}  file {os.path.basename(f)}  genes={len(d)}")
    print("groups:",sorted(set(con.iloc[0])|set(con.iloc[1])))
    st=pd.read_csv(dpath(osd,"*SampleTable*GLbulkRNAseq.csv"),index_col=0)["condition"]; print(st.value_counts().to_dict())
    for c in con.columns[:len(con.columns)//2]:
        pa=d["Adj.p.value_"+c]; pp=d["P.value_"+c]
        print(f"  {c[:150]:150s} padj<0.05:{(pa<0.05).sum():6d}  padj<0.1:{(pa<0.1).sum():6d}  P<=0.05:{(pp<=0.05).sum():6d}")
