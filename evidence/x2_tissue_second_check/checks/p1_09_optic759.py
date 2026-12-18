"""X2-E OSD-759 optic nerve: per-sample muscle fraction, myelin, Myh13 / myosin-isoform profile vs limb muscle references."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
MUS=["Acta1","Ckm","Mylpf","Myh1","Myh4","Tnnt3","Tnni2","Tnnc2","Myl1","Actn3","Pvalb","Atp2a1"]
ISO=["Myh1","Myh2","Myh4","Myh7","Myh13","Myh3","Myh8","Myh6"]
MY=["Mbp","Plp1","Mog","Mobp","Mag","Cldn11"]
AST=["Gfap","Aqp4","Slc1a3"]
G=sorted(set(MUS+ISO+MY+AST+["Tnnt1","Tnni1","Mb","Des","Ttn","Neb","Chrna1","Myod1","Myf5","Pax7"]))
M={o:marker_cpm(o,G) for o in (759,236,274,576)}
for o in M: M[o].index=[short(i) for i in M[o].index]
m=M[759]
ref=M[236][MUS].median(); refTA=M[576][MUS].median()
bg=0 # no pure optic nerve without muscle exists on disk: bg=0 is a stated assumption (muscle genes absent in pure nerve)
f_q=((m[MUS]-0)/ref).median(axis=1); f_ta=((m[MUS]-0)/refTA).median(axis=1)
T=pd.DataFrame({"muscle_frac_quadref":f_q,"muscle_frac_TAref":f_ta,"muscle_panel_cpm":m[MUS].sum(axis=1),"myelin_panel_cpm":m[MY].sum(axis=1),
                "Acta1_cpm":m["Acta1"],"Ckm_cpm":m["Ckm"],"Myh13_cpm":m["Myh13"],"Myh3_cpm":m["Myh3"],"Myh7_cpm":m["Myh7"],"Myh2_cpm":m["Myh2"],"Mbp_cpm":m["Mbp"]})
T["group"]=[ "_".join(i.split("_")[2:3]) for i in T.index]
T=T.sort_values("muscle_frac_TAref")
print(T.round(3).to_string())
T.to_csv(f"{OUT}/out/osd759_per_sample.csv")
print("\nSummary muscle_frac (quad ref): min/median/max",T.muscle_frac_quadref.min().round(3),T.muscle_frac_quadref.median().round(3),T.muscle_frac_quadref.max().round(3))
print("n samples with Acta1 raw-based CPM>1000:",(T.Acta1_cpm>1000).sum(),"of",len(T))
print("Spearman muscle panel vs myelin panel:",T[["muscle_panel_cpm","myelin_panel_cpm"]].corr(method="spearman").iloc[0,1].round(3))
print("\nMyosin isoform profile (median CPM): ")
iso=pd.DataFrame({"OSD759_ON":m[ISO].median(),"quad236":M[236][ISO].median(),"soleus274":M[274][ISO].median(),"TA576":M[576][ISO].median()})
print(iso.round(1)); 
print("\nIsoform shares of the five-gene fast/slow set (Myh1,Myh2,Myh4,Myh7,Myh13), %:")
sh=iso.loc[["Myh1","Myh2","Myh4","Myh7","Myh13"]]; print((sh/sh.sum()*100).round(1))
# per-sample Myh13 share among the muscle-rich ones
rich=T.index[T.muscle_frac_TAref>0.2]
print("\nMyh13 / (Acta1) ratio per rich sample vs limb muscle:",
      (m.loc[rich,"Myh13"]/m.loc[rich,"Acta1"]).describe().round(4).to_dict(),
      "quad:",(M[236]["Myh13"]/M[236]["Acta1"]).median().round(5),"TA:",(M[576]["Myh13"]/M[576]["Acta1"]).median().round(5),"sol:",(M[274]["Myh13"]/M[274]["Acta1"]).median().round(5))
