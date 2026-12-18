"""Mechanism check for X2-I: effect of V1 on per-gene dispersion in the all-groups model (OSD-576)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
from pydeseq2.dds import DeseqDataSet
cnt,st,con=load_study(576)
out={}
for lab,drop in [("all",[]),("excl_V1",["RR23_R-TA_VIV_V1"])]:
    keep=[i for i in st.index if i not in drop]
    c=prefilter(np.rint(cnt[keep]).astype(int))
    meta=pd.DataFrame({"condition":st[keep].values},index=keep)
    dds=DeseqDataSet(counts=c.T,metadata=meta,design="~condition",n_cpus=2,quiet=True); dds.deseq2()
    d=dds.var["dispersions"]; out[lab]=d
    print(lab,"genes",len(d),"median dispersion",round(float(d.median()),4),"mean",round(float(d.mean()),4),"genes with replaced outliers:",int(dds.var["replaced"].sum()) if "replaced" in dds.var else "NA")
j=pd.concat(out,axis=1).dropna()
print("median ratio dispersion(all)/dispersion(excl_V1) per gene:",round(float((j["all"]/j["excl_V1"]).median()),3),"; share of genes with ratio>1.5:",round(float(((j['all']/j['excl_V1'])>1.5).mean()),3))
