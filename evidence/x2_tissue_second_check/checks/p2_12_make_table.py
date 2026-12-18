"""Assemble de_consequences.csv"""
import sys,glob; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
S=pd.concat([pd.read_csv(f) for f in glob.glob(f"{OUT}/out/scen_*.csv")]).drop_duplicates(["osd","scenario","contrast"])
P=pd.read_csv(f"{OUT}/out/pairwise_sensitivity.csv")
nasa={}
def nasa_counts(osd,num,den):
    d,name=nasa_contrast(osd,num,den)
    return dict(nasa_sig_padj05=int((d.padj<0.05).sum()),nasa_sig_padj10=int((d.padj<0.1).sum()),nasa_sig_p05=int((d.pvalue<=0.05).sum()),nasa_n_tested=int(d.padj.notna().sum()))
claims=[("X2-G",244,"F30_vs_G30","Space.Flight....30.day...On.Earth...Upon.euthanasia","Ground.Control....30.day...On.Earth...Upon.euthanasia","5,853 all; 13 without 2 affected flight samples"),
 ("X2-G (context)",244,"F60_vs_G60","Space.Flight....60.day...On.ISS...Carcass","Ground.Control....60.day...On.Earth...Carcass",""),
 ("X2-H",515,"F_vs_G","Space.Flight","Ground.Control","1,333 all; 118 without affected"),
 ("X2-I",576,"F_vs_G","Space.Flight","Ground.Control","(not involving VIV) - not claimed"),
 ("X2-I",576,"F_vs_V","Space.Flight","Vivarium.Control","adds ~2,800, removes none"),
 ("X2-I",576,"G_vs_V","Ground.Control","Vivarium.Control","adds ~2,800, removes none")]
rows=[]
for cl,osd,cn,num,den,claimed in claims:
    n=nasa_counts(osd,num,den)
    for _,r in S[(S.osd==osd)&(S.contrast==cn)].iterrows():
        rows.append(dict(claim=cl,osd=osd,contrast=cn,claimed_by_first_checker=claimed,scenario=r.scenario,model="all groups in one model (NASA-style, pydeseq2)",
            n_excluded=r.n_excluded,excluded_samples=r.excluded,n_group_num=r.n_num,n_group_den=r.n_den,
            sig_padj05=r.sig_padj05,sig_padj10=r.sig_padj10,sig_p05=r.sig_p05,sig_padj05_abslfc1=r.sig_padj05_lfc1,n_tested=r.n_tested,**n))
pw=P.copy()
for _,r in pw.iterrows():
    cl="X2-G" if r.osd==244 else ("X2-H" if r.osd==515 else "X2-I")
    cn={244:"F30_vs_G30",515:"F_vs_G"}.get(r.osd,"F_vs_V" if "Space" in r.label else "G_vs_V")
    rows.append(dict(claim=cl,osd=r.osd,contrast=cn,scenario="pairwise "+("excluded" if "excl" in r.label else "all"),model="only the two compared groups (sensitivity)",
        n_group_num=r.n_num,n_group_den=r.n_den,sig_padj05=r.sig_padj05,sig_padj10=r.sig_padj10,sig_p05=r.sig_p05,n_tested=r.n_tested,label=r.label))
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/../de_consequences.csv",index=False)
pd.set_option("display.width",250); print(D[["claim","contrast","scenario","model","n_excluded","sig_padj05","sig_padj10","sig_p05","nasa_sig_padj05"]].to_string(index=False))
