"""Which threshold in NASA's published table would give the 'first checker' numbers (5,853 / 1,333 / ~2,800 diff)?"""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
tests={244:("Space Flight & ~30 day & On Earth & Upon euthanasia","Ground Control & ~30 day & On Earth & Upon euthanasia"),515:("Space Flight","Ground Control"),576:None}
def tab(osd,num,den):
    f=dpath(osd,"*differential_expression_GLbulkRNAseq.csv"); h=pd.read_csv(f,nrows=0).columns
    c1=f"({num})v({den})"; c2=f"({den})v({num})"
    c=c1 if f"Log2fc_{c1}" in h else c2; sgn=1 if c==c1 else -1
    d=pd.read_csv(f,usecols=["ENSEMBL","SYMBOL","Log2fc_"+c,"P.value_"+c,"Adj.p.value_"+c]); d.columns=["ENSEMBL","SYMBOL","lfc","p","padj"]; d["lfc"]*=sgn
    return d,c
for osd in (244,515):
    d,c=tab(osd,*tests[osd]); print(f"\nOSD-{osd} NASA contrast column: {c}  (flight-over-ground sign applied)")
    print("tested (padj not NA):",int(d.padj.notna().sum()),"total rows",len(d))
    for name,mask in [("padj<0.05",d.padj<0.05),("padj<0.01",d.padj<0.01),("padj<0.001",d.padj<0.001),("padj<0.1",d.padj<0.1),("p<=0.05",d.p<=0.05),("p<0.01",d.p<0.01),
        ("padj<0.05 & |lfc|>0.585",(d.padj<0.05)&(d.lfc.abs()>0.585)),("padj<0.05 & |lfc|>1",(d.padj<0.05)&(d.lfc.abs()>1)),("padj<0.05 & |lfc|>0.5",(d.padj<0.05)&(d.lfc.abs()>0.5)),
        ("padj<0.1 & |lfc|>1",(d.padj<0.1)&(d.lfc.abs()>1)),("p<0.05 & |lfc|>1",(d.p<0.05)&(d.lfc.abs()>1)),("p<0.01 & |lfc|>1",(d.p<0.01)&(d.lfc.abs()>1)),("padj<0.05 up",(d.padj<0.05)&(d.lfc>0)),("padj<0.05 down",(d.padj<0.05)&(d.lfc<0))]:
        print(f"  {name:28s} {int(mask.sum()):6d}")
