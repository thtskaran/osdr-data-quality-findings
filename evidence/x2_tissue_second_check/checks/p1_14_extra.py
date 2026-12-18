import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
from scipy.stats import spearmanr
pd.set_option("display.width",250)
# (a) OSD-248 G4 / G6 / F3
G=["Sftpc","Sftpb","Sftpa1","Ager","Napsa","Alb","Apoa1","Ttr","Fgb","Adipoq","Plin1","Igkc","Ighm","Cd79a","Hba-a1"]
d=evidence(248,["LNG_GC_ISS-T_Rep4_G4","LNG_GC_ISS-T_Rep6_G6","LNG_FLT_ISS-T_Rep3_F3"],G)
w=d.pivot(index="gene",columns="sample",values="cpm").loc[G]; w["study_median_cpm"]=d.drop_duplicates("gene").set_index("gene").loc[G].others_median_cpm
r=d.pivot(index="gene",columns="sample",values="raw").loc[G]; r.columns=[c+"_raw" for c in r.columns]
print("OSD-248 CPM (and raw counts):"); print(pd.concat([w,r],axis=1).round(1).to_string())
d.to_csv(f"{OUT}/out/evidence_248_G4_G6_F3.csv",index=False)
# (b) overall typicality of each named sample: Spearman of log2CPM profile against median of all other samples of the same study
def typicality(osd,names):
    cnt=load_counts(osd); cnt.columns=[short(c) for c in cnt.columns]; cp=cpm(cnt); keep=cp.median(axis=1)>5; L=np.log2(cp[keep]+1)
    out={}
    for c in L.columns:
        out[c]=spearmanr(L[c],L.drop(columns=c).median(axis=1))[0]
    s=pd.Series(out); return s
for osd,names in [(274,["SLS_WCar_DI_CTRLSet_Rep1_M34","SLS_WCar_CryoC_FirstSet_Rep3_M63","SLS_WCar_CryoC_ThirdSet_Rep2_M41"]),(580,["RRRM2_HRT_FLT_ISS-T_YNG_FY7"]),(236,["Quad_Euth_I_RNAlat_Rep2_M2"])]:
    s=typicality(osd,names); print(f"\nOSD-{osd}: Spearman of sample profile vs median of the others: median {s.median():.3f}, min {s.min():.3f}, max {s.max():.3f}")
    for n in names: print(f"   {n}: {s[n]:.3f}  (rank from lowest {int(s.rank()[n])} of {len(s)})")
