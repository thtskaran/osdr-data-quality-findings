"""Negative control for X2-E: retina from the SAME animals (OSD-758) should carry no skeletal-muscle signal; and flight vs ground muscle-share test in 759."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
from scipy import stats
MUS=["Acta1","Ckm","Mylpf","Myh1","Myh4","Tnnt3","Tnni2","Tnnc2","Myl1","Actn3","Pvalb","Atp2a1"]
m=marker_cpm(758,MUS+["Myh13","Rho","Sag","Rcvrn"]); 
print("OSD-758 retina n=",len(m)); print("muscle panel CPM min/median/max:",m[MUS].sum(axis=1).min().round(1),m[MUS].sum(axis=1).median().round(1),m[MUS].sum(axis=1).max().round(1))
print("Acta1 CPM min/median/max",m.Acta1.min().round(2),m.Acta1.median().round(2),m.Acta1.max().round(2),"| Myh13",m.Myh13.median().round(2),"| Rho median",m.Rho.median().round(0))
T=pd.read_csv(f"{OUT}/out/osd759_per_sample.csv",index_col=0)
a=T[T.group=="FLT"].muscle_frac_TAref; b=T[T.group=="HGC"].muscle_frac_TAref
print("\nOSD-759 muscle fraction (TA ref) FLT n=%d median %.3f ; HGC n=%d median %.3f ; Mann-Whitney p=%.3f"%(len(a),a.median(),len(b),b.median(),stats.mannwhitneyu(a,b).pvalue))
print("samples with myelin panel <500 CPM:",(T.myelin_panel_cpm<500).sum(),"->",list(T.index[T.myelin_panel_cpm<500]))
print("Mbp CPM min/median/max:",T.Mbp_cpm.min().round(0),T.Mbp_cpm.median().round(0),T.Mbp_cpm.max().round(0))
