"""Marker-ratio estimate of foreign-tissue read fraction (no mixture model, no fitting):
   f = median over panel genes of (CPM_sample - CPM_study_median) / (CPM_reference_tissue - CPM_study_median)
   References are medians of unflagged samples of studies of the pure tissue on disk.
   Validated by read-level in-silico mixing of pure samples (see p1_07)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
MUS=["Acta1","Ckm","Mylpf","Myh1","Myh4","Tnnt3","Tnni2","Tnnc2","Myl1","Actn3","Pvalb","Atp2a1"]
LIV=["Alb","Apoa1","Apoa2","Apoc3","Apoh","Ttr","Fgb","Fga","Fgg","Ahsg","Serpina1a","Serpina1b","Trf","Fabp1","Rbp4"]
HRT=["Myh6","Nppa","Myl7","Tnnt2","Nppb","Myl4"]
ALL=sorted(set(MUS+LIV+HRT))
def getm(osd):
    m=marker_cpm(osd,ALL); m.index=[short(i) for i in m.index]; return m
M={o:getm(o) for o in [248,379,245,236,274,580,576,244,515,759]}
def ref(osd,genes,exclude=()):
    m=M[osd][genes]; keep=[i for i in m.index if i not in exclude]
    return m.loc[keep].median()
# references (pure tissue medians). Liver: OSD-379 + OSD-245 unflagged (muscle panel < 100 CPM).
def unflagged(osd,minus=MUS,thr=100):
    m=M[osd]; return [i for i in m.index if m.loc[i,minus].sum()<thr]
liv_ref=pd.concat([M[379].loc[unflagged(379)],M[245].loc[unflagged(245)]])[LIV].median()
mus_refs={"quad_236":M[236][MUS].median(),"TA_576":M[576][MUS].median()}
# heart ref: OSD-580 samples with Myh6 > 8000
hm=M[580]; hrt_ref=hm.loc[hm["Myh6"]>8000][HRT].median()
def frac(sample_row,bgmed,refv,genes):
    num=(sample_row[genes]-bgmed[genes]); den=(refv[genes]-bgmed[genes])
    ok=den>0
    r=(num[ok]/den[ok])
    return float(np.median(r)), float(np.percentile(r,25)), float(np.percentile(r,75))
rows=[]
def add(claim,osd,s,kind,refname,refv,genes):
    m=M[osd]; 
    c=[i for i in m.index if i==s or i.endswith(s)]
    assert len(c)==1,(s,c); c=c[0]
    bg=m.drop(index=c).median()
    f,lo,hi=frac(m.loc[c],bg,refv,genes)
    rows.append(dict(claim=claim,osd=osd,sample=c,foreign=kind,reference=refname,frac_median=round(f,4),iqr_lo=round(lo,4),iqr_hi=round(hi,4)))
named=[("X2-A",248,"LNG_FLT_ISS-T_Rep3_F3","liver"),("X2-A",248,"LNG_GC_ISS-T_Rep6_G6","liver"),("X2-A",248,"LNG_GC_ISS-T_Rep4_G4","liver"),
 ("X2-A",248,"LNG_GC_ISS-T_Rep9_G9","muscle"),
 ("X2-B",379,"RR8_LVR_FLT_ISS-T_OLD_FI16","muscle"),("X2-B",379,"RR8_LVR_FLT_ISS-T_OLD_FI17","muscle"),("X2-B",379,"RR8_LVR_VIV_ISS-T_OLD_VI14","muscle"),
 ("X2-B",379,"RR8_LVR_GC_LAR_YNG_GL5","muscle"),("X2-B",379,"RR8_LVR_VIV_LAR_YNG_VL1","muscle"),("X2-B",379,"RR8_LVR_VIV_ISS-T_OLD_VI16","muscle"),("X2-B",379,"RR8_LVR_BSL_ISS-T_YNG_BI16","muscle"),
 ("X2-B",245,"LVR_BSL_ISS-T_Rep9_B8","muscle"),
 ("X2-B",236,"Quad_Euth_I_RNAlat_Rep2_M2","liver"),
 ("X2-C",274,"SLS_WCar_CryoC_FirstSet_Rep3_M63","liver"),("X2-C",274,"SLS_WCar_CryoC_ThirdSet_Rep2_M41","liver"),("X2-C",274,"SLS_WCar_CryoC_ThirdSet_Rep1_M31","liver"),
 ("X2-C",274,"SLS_WCar_DI_CTRLSet_Rep1_M34","heart")]
for cl,osd,s,kind in named:
    if kind=="liver": add(cl,osd,s,kind,"liver_379+245",liv_ref,LIV)
    elif kind=="muscle":
        for k,v in mus_refs.items(): add(cl,osd,s,kind,k,v,MUS)
    else: add(cl,osd,s,kind,"heart_580",hrt_ref,HRT)
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/out/fraction_estimates_named.csv",index=False)
print(D.to_string(index=False))
# all samples in liver studies: muscle fraction distribution
print("\nMuscle fraction (TA ref) across ALL liver samples of OSD-379 / OSD-245, sorted:")
for osd in (379,245):
    m=M[osd]; bg=m.median()
    fr={i:frac(m.loc[i],bg,mus_refs["TA_576"],MUS)[0] for i in m.index}
    s=pd.Series(fr).sort_values(ascending=False)
    print(osd,"n>=10%:",(s>=.10).sum(),"n>=5%:",(s>=.05).sum(),"n>=2%:",(s>=.02).sum(),"n>=1%:",(s>=.01).sum(),"of",len(s))
    print(s.head(15).round(3).to_string())
    s.to_csv(f"{OUT}/out/muscle_fraction_all_{osd}.csv")
