import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
from scipy.stats import spearmanr
d=pd.read_csv(f"{OUT}/out/osd580_composition.csv",index_col=0)
d["route"]=["ISS-T" if "ISS-T" in i else "LAR" for i in d.index]
print(d.groupby("route")[["blood_share_nonjunk","heart_share_nonjunk","junk_frac_of_reads"]].agg(["median","max"]).round(3))
print("n samples >20% globin of non-junk reads, by route:",d[d.blood_share_nonjunk>0.2].route.value_counts().to_dict())
c=load_counts(580); c.columns=[short(x) for x in c.columns]
a,b="RRRM2_HRT_VIV_ISS-T_OLD_VO12","RRRM2_HRT_VIV_LAR_OLD_VO12"
print("VO12 ISS-T vs LAR: Spearman of counts",round(spearmanr(c[a],c[b])[0],3),"; identical count vectors:",bool((c[a]==c[b]).all()))
cp=cpm(c); L=np.log2(cp+1); print("typicality-ish: Spearman log CPM",round(spearmanr(L[a],L[b])[0],3))
