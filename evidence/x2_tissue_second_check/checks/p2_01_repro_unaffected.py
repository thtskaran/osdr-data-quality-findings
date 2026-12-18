"""Part 2 step 1: reproduce NASA's DESeq2 table with pydeseq2 on a study with no known problem (OSD-211 spleen, NF_RCP 2.1.0, DESeq2 1.46.0)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
osd=int(sys.argv[1]) if len(sys.argv)>1 else 211
cnt,st,con=load_study(osd)
print("OSD",osd,"samples",cnt.shape[1],"groups:",st.value_counts().to_dict())
# marker screen of study for foreign tissue (quick, for the record)
m=marker_cpm(osd,sorted({g for v in PANELS.values() for g in v}))
P=pd.DataFrame({k:m[[g for g in v if g in m.columns]].sum(axis=1) for k,v in PANELS.items()})
print("panel medians/max:",P.median().round(0).to_dict(),P.max().round(0).to_dict())
pairs=[(con.loc[con.index[0],c],con.loc[con.index[1],c]) for c in con.columns]
pairs=[p for i,p in enumerate(pairs) if i < len(pairs)//2]   # first half = one direction of every pair
import time; t=time.time()
res=run_deseq(cnt,st,pairs)
print("pydeseq2 time",round(time.time()-t),"s")
rows=[]
for (num,den),mine in res.items():
    nasa,name=nasa_contrast(osd,num,den,con)
    r,j=compare(nasa,mine); r["contrast"]=name; rows.append(r)
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/out/repro_unaffected_OSD{osd}.csv",index=False)
pd.set_option("display.width",250)
print(D.drop(columns=["contrast"]).round(4).to_string())
print("\nMEDIANS across contrasts:\n",D.drop(columns=["contrast"]).median().round(4).to_string())
