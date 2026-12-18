"""X2-D: is OSD-580 FY7 'mostly blood'? Composition with and without small-RNA/mito 'junk' genes; heart vs blood markers across all 78 samples."""
import sys,re; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from common import *
cnt=load_counts(580); sym=load_symbols()
cnt.columns=[short(c) for c in cnt.columns]
cnt=cnt[~cnt.index.astype(str).str.startswith("ERCC")]
s=pd.Series([sym.get(i,i) for i in cnt.index],index=cnt.index)
mt_ids=[i for i in cnt.index if re.match(r"ENSMUSG000000643[3-7]\d$",i)]  # mouse chrM genes
smallrna=s[s.str.match(r"^(Rn7s|Rn7sk|Rpph1|Rmrp|Rny|Rnu|Snor|Gm2\d{4}|Mir|Rn4|Rnase)")].index.tolist()
junk=set(mt_ids)|set(smallrna)
tot=cnt.sum()
junk_frac=cnt.loc[list(junk)].sum()/tot
nj=cnt.drop(index=list(junk)); ntot=nj.sum()
cp=nj/ntot*1e6; cp.index=[sym.get(i,i) for i in cp.index]; cp=cp.groupby(level=0).sum()
D=pd.DataFrame({"junk_frac_of_reads":junk_frac,"nonjunk_reads":ntot,
  "Myh6":cp.loc["Myh6"],"Ttn":cp.loc["Ttn"],"Tnnt2":cp.loc["Tnnt2"],"Myl2":cp.loc["Myl2"],
  "Hbb_bs":cp.loc["Hbb-b1|Hbb-bs"],"Hba_a1":cp.loc["Hba-a1"],"Hba_a2":cp.loc["Hba-a2"],"Hbb_bt":cp.loc["Hbb-bt"]})
D["blood_share_nonjunk"]=(D.Hbb_bs+D.Hba_a1+D.Hba_a2+D.Hbb_bt)/1e6
D["heart_share_nonjunk"]=(cp.loc[["Myh6","Ttn","Tnnt2","Myl2","Myl3","Actc1","Myl7","Nppa","Mb","Atp2a2"]].sum())/1e6
D["heart_to_blood"]=D.heart_share_nonjunk/D.blood_share_nonjunk
D.to_csv(f"{OUT}/out/osd580_composition.csv")
pd.set_option("display.width",250)
print("n samples",len(D)); print(D.describe().round(3).T[["min","25%","50%","75%","max"]])
print("\nFY7 and ranks (1=highest):")
print(D.loc[[i for i in D.index if i.endswith("FY7")]].T.round(4))
for c in D.columns:
    r=D[c].rank(ascending=False)[[i for i in D.index if i.endswith("FY7")][0]]
    print(c,"rank",int(r),"of",len(D))
print("\nSamples with highest blood share (non-junk):"); print(D.sort_values("blood_share_nonjunk",ascending=False).head(8)[["junk_frac_of_reads","blood_share_nonjunk","heart_share_nonjunk","Myh6"]].round(3))
print("\nSamples with lowest heart_to_blood:"); print(D.sort_values("heart_to_blood").head(8)[["junk_frac_of_reads","blood_share_nonjunk","heart_share_nonjunk","Myh6","heart_to_blood"]].round(3))
