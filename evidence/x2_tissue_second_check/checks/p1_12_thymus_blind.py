"""X2-F blind identification of 'not ordinary thymus' samples in OSD-244 and OSD-515.
Method (no mixture model, defined before looking at the claim's names):
 1. thymocyte core = Rag1, Rag2, Dntt, Ptcra, Cd8b1, Cd8a, Cd4, Cd3e, Cd1d1 (CPM sum). Depleted if < 50% of study median; 'severely' if < 20%.
 2. foreign-tissue panels (CPM sums): skeletal muscle, heart, lung, liver, blood(globins/erythroid), fat. Foreign-positive if a panel exceeds
    max(floor, 5 x its median in the thymocyte-rich half of the study): floors muscle 1000, heart 1000, lung 1000, liver 2000, blood 8000, fat 3000.
 3. whole-transcriptome check: Spearman r of log2(CPM+1) (genes with median CPM>5) against the median profile of the thymocyte-rich half.
Tiers: T1 = severe depletion (<20% median) ; T2 = depleted (<50%) ; T3 = thymocytes preserved but foreign panel positive.
Sensitivity: thresholds x0.5 and x2 reported."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
from scipy.stats import spearmanr
FLOOR={"skmuscle":1000,"heart":1000,"lung":1000,"liver":2000,"blood":8000,"fat":3000}
def analyse(osd,mult=1.0):
    genes=sorted({g for v in PANELS.values() for g in v})
    m=marker_cpm(osd,genes); m.index=[short(i) for i in m.index]
    P=pd.DataFrame({k:m[[g for g in v if g in m.columns]].sum(axis=1) for k,v in PANELS.items()})
    med=P.thymocyte.median()
    rich=P.index[P.thymocyte>=med]
    out=pd.DataFrame(index=P.index)
    out["thymocyte"]=P.thymocyte; out["thym_pct_of_median"]=100*P.thymocyte/med
    for k,fl in FLOOR.items():
        thr=max(fl*mult,5*P.loc[rich,k].median())
        out[k]=P[k]; out[k+"_pos"]=P[k]>thr
    out["foreign_n"]=out[[k+"_pos" for k in FLOOR]].sum(axis=1)
    out["foreign_list"]=[",".join(k for k in FLOOR if out.loc[i,k+"_pos"]) for i in out.index]
    return out
def transcriptome_r(osd):
    cnt=load_counts(osd); cnt.columns=[short(c) for c in cnt.columns]
    cp=cpm(cnt); keep=cp.median(axis=1)>5; L=np.log2(cp[keep]+1)
    genes=sorted({g for v in PANELS.values() for g in v}); 
    P=marker_cpm(osd,genes); P.index=[short(i) for i in P.index]
    th=P[PANELS["thymocyte"]].sum(axis=1)
    rich=th.index[th>=th.median()]
    core=L[rich].median(axis=1)
    return pd.Series({c:spearmanr(L[c],core)[0] for c in L.columns})
res={}
import sys
for osd in [int(x) for x in (sys.argv[1:] or ['244','515'])]:
    o=analyse(osd); o["rho_vs_core"]=transcriptome_r(osd)
    o["T1"]=o.thym_pct_of_median<20; o["T2"]=(o.thym_pct_of_median<50)&~o.T1
    o["T3"]=(o.thym_pct_of_median>=50)&(o.foreign_n>0)
    o["tier"]=np.where(o.T1,"T1",np.where(o.T2,"T2",np.where(o.T3,"T3","clean")))
    for mult in (0.5,2.0):
        o2=analyse(osd,mult); o[f"foreign_n_x{mult}"]=o2.foreign_n
    o=o.sort_values("thym_pct_of_median"); res[osd]=o
    o.to_csv(f"{OUT}/out/thymus_blind_{osd}.csv")
    print(f"\n=== OSD-{osd}  n={len(o)}  thymocyte median CPM-sum={o.thymocyte.median()/ (o.thym_pct_of_median.median()/100):.0f}")
    print(o.tier.value_counts().to_dict())
    pd.set_option("display.width",250); pd.set_option("display.max_rows",100)
    print(o[o.tier!="clean"][["thymocyte","thym_pct_of_median","rho_vs_core","foreign_list","foreign_n_x0.5","foreign_n_x2.0","tier"]].round(2).to_string())
    print("clean samples: rho_vs_core min/median:",o[o.tier=="clean"].rho_vs_core.min().round(3),o[o.tier=="clean"].rho_vs_core.median().round(3))
    print("flagged samples rho_vs_core:",o[o.tier!="clean"].rho_vs_core.round(3).describe()[["min","50%","max"]].to_dict())
