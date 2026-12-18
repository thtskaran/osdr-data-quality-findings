"""Validate the marker-ratio method: read-level in-silico mixtures of pure samples at known fractions.
Positive control: liver(379, unflagged)+f*muscle(TA 576) read mix, estimated with muscle ref from QUAD(236) (independent study) and liver bg.
Positive control 2: soleus(274 unflagged)+f*liver(245) estimated with liver ref from 379.
Negative control: f=0 (pure samples)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
rng=np.random.default_rng(1)
MUS=["Acta1","Ckm","Mylpf","Myh1","Myh4","Tnnt3","Tnni2","Tnnc2","Myl1","Actn3","Pvalb","Atp2a1"]
LIV=["Alb","Apoa1","Apoa2","Apoc3","Apoh","Ttr","Fgb","Fga","Fgg","Ahsg","Serpina1a","Serpina1b","Trf","Fabp1","Rbp4"]
ALL=sorted(set(MUS+LIV))
def getm(osd):
    m=marker_cpm(osd,ALL); m.index=[short(i) for i in m.index]; return m
M={o:getm(o) for o in [379,245,236,274,576]}
pure_liv379=[i for i in M[379].index if M[379].loc[i,MUS].sum()<5]
pure_liv245=[i for i in M[245].index if M[245].loc[i,MUS].sum()<5]
pure_sol=[i for i in M[274].index if M[274].loc[i,LIV].sum()<20]
pure_ta=[i for i in M[576].index if i!="R-TA_VIV_V1" and "VIV_V1"!=i[-6:] and M[576].loc[i,MUS].sum()>50000]
print("pure sets",len(pure_liv379),len(pure_liv245),len(pure_sol),len(pure_ta))
def est(row,bg,ref,genes):
    num=row[genes]-bg[genes]; den=ref[genes]-bg[genes]; ok=den>0
    return float(np.median((num[ok]/den[ok])))
res=[]
# test 1: liver 379 + TA 576 mix; ref = quad 236; background = median of pure liver 379 (what study median would be)
ref_q=M[236][MUS].median(); bg1=M[379].loc[pure_liv379].median()
for f in [0,0.01,0.02,0.05,0.10,0.20,0.40]:
    e=[]
    for _ in range(200):
        a=M[379].loc[rng.choice(pure_liv379)]; b=M[576].loc[rng.choice(pure_ta)]
        mix=(1-f)*a+f*b
        e.append(est(mix,bg1,ref_q,MUS))
    res.append(dict(test="muscle into liver (ref=quad)",true=f,est_median=np.median(e),est_p5=np.percentile(e,5),est_p95=np.percentile(e,95)))
# test 2: soleus 274 + liver 245 mix; ref = liver 379
ref_l=M[379].loc[pure_liv379][LIV].median(); bg2=M[274].loc[pure_sol].median()
for f in [0,0.01,0.02,0.05,0.10,0.20,0.40]:
    e=[]
    for _ in range(200):
        a=M[274].loc[rng.choice(pure_sol)]; b=M[245].loc[rng.choice(pure_liv245)]
        mix=(1-f)*a+f*b
        e.append(est(mix,bg2,ref_l,LIV))
    res.append(dict(test="liver into soleus (ref=379)",true=f,est_median=np.median(e),est_p5=np.percentile(e,5),est_p95=np.percentile(e,95)))
R=pd.DataFrame(res).round(4); print(R.to_string(index=False)); R.to_csv(f"{OUT}/out/validation_mixtures.csv",index=False)
