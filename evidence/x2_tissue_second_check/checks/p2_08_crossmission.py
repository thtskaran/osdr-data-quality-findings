"""Do cross-mission thymus flight signals depend on the affected samples?
Missions: OSD-244 (F30 vs G30; also F60 vs G60), OSD-515 (F vs G), OSD-421 (NASA table F vs G; no affected samples by blind screen), OSD-289 (NASA table; MHU-1 uG vs ground; MHU-2 uG vs vivarium; no affected samples)."""
import sys; sys.path.insert(0,"<project>/research_notes/NASA record verification/x2_tissue_second_check/checks")
from de_lib import *
from scipy.stats import spearmanr, pearsonr
sym=load_symbols()
def nasa_tab(osd,numtxt,dentxt):
    f=dpath(osd,"*differential_expression_GLbulkRNAseq.csv"); h=pd.read_csv(f,nrows=0).columns
    c1=f"({numtxt})v({dentxt})"; c2=f"({dentxt})v({numtxt})"
    c=c1 if "Log2fc_"+c1 in h else c2; sg=1 if c==c1 else -1
    d=pd.read_csv(f,usecols=["ENSEMBL","Log2fc_"+c,"Adj.p.value_"+c]).set_index("ENSEMBL"); d.columns=["lfc","padj"]; d["lfc"]*=sg; return d
def mine(osd,sc,cn):
    d=pd.read_csv(f"{EXT}/de/{osd}_{sc}_{cn}.csv.gz",index_col=0)[["log2FoldChange","padj"]]; d.columns=["lfc","padj"]; return d
T={}
T["244_NASA_F30vG30"]=nasa_tab(244,"Space Flight & ~30 day & On Earth & Upon euthanasia","Ground Control & ~30 day & On Earth & Upon euthanasia")
T["515_NASA_FvG"]=nasa_tab(515,"Space Flight","Ground Control")
T["421_NASA_FvG"]=nasa_tab(421,"Space Flight","Ground Control")
T["289_NASA_MHU1_uG_vs_GC"]=nasa_tab(289,"MHU-1 & Space Flight & uG","MHU-1 & Ground Control & 1G on Earth")
T["289_NASA_MHU2_uG_vs_VIV"]=nasa_tab(289,"MHU-2 & Space Flight & uG","MHU-2 & Vivarium Control & 1G on Earth")
T["244_py_all"]=mine(244,"all","F30_vs_G30"); T["244_py_exclT1"]=mine(244,"excl_blindT1","F30_vs_G30"); T["244_py_excl2named"]=mine(244,"excl_2named_flightLAR","F30_vs_G30")
T["515_py_all"]=mine(515,"all","F_vs_G"); T["515_py_exclF7F8F9"]=mine(515,"excl_F7F8F9","F_vs_G"); T["515_py_excl5named"]=mine(515,"excl_5named","F_vs_G")
T["244_py_all_F60vG60"]=mine(244,"all","F60_vs_G60"); T["244_py_exclT1_F60vG60"]=mine(244,"excl_blindT1","F60_vs_G60")
rows=[]
def pair(a,b):
    A,B=T[a],T[b]; j=A.join(B,how="inner",lsuffix="_a",rsuffix="_b").dropna(subset=["lfc_a","lfc_b"])
    j=j[(j.padj_a.notna())&(j.padj_b.notna())]
    r=spearmanr(j.lfc_a,j.lfc_b)[0]
    sa=j.padj_a<0.05; sb=j.padj_b<0.05; both=sa&sb; conc=both&(np.sign(j.lfc_a)==np.sign(j.lfc_b))
    rows.append(dict(a=a,b=b,n_shared_tested=len(j),spearman_lfc_all_genes=round(r,3),sig_a=int(sa.sum()),sig_b=int(sb.sum()),sig_both=int(both.sum()),sig_both_same_sign=int(conc.sum()),
                     spearman_lfc_sig_in_either=round(spearmanr(j.lfc_a[sa|sb],j.lfc_b[sa|sb])[0],3)))
    return j
# main comparisons
for a in ["244_NASA_F30vG30","244_py_all","244_py_exclT1","244_py_excl2named"]:
    for b in ["515_NASA_FvG","515_py_all","515_py_exclF7F8F9","515_py_excl5named","421_NASA_FvG","289_NASA_MHU1_uG_vs_GC","289_NASA_MHU2_uG_vs_VIV"]:
        if a.startswith("244_NASA") and b.startswith("515_py"): continue
        if a.startswith("244_py") and b=="515_NASA_FvG" and a!="244_py_all": pass
        pair(a,b)
for a in ["515_NASA_FvG","515_py_all","515_py_exclF7F8F9","515_py_excl5named"]:
    for b in ["421_NASA_FvG","289_NASA_MHU1_uG_vs_GC","289_NASA_MHU2_uG_vs_VIV"]: pair(a,b)
pair("421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"); pair("421_NASA_FvG","289_NASA_MHU2_uG_vs_VIV"); pair("289_NASA_MHU1_uG_vs_GC","289_NASA_MHU2_uG_vs_VIV")
for a in ["244_py_all_F60vG60","244_py_exclT1_F60vG60"]:
    for b in ["515_py_all","515_py_exclF7F8F9","421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"]: pair(a,b)
pair("244_py_all","244_py_all_F60vG60"); pair("244_py_exclT1","244_py_exclT1_F60vG60")
D=pd.DataFrame(rows); D.to_csv(f"{OUT}/out/crossmission_pairs.csv",index=False)
pd.set_option("display.width",250); pd.set_option("display.max_rows",100)
print(D.to_string(index=False))
# genes replicated in >=2 independent missions (padj<0.05, same sign), among {244,515,421,289-MHU1}
def replicated(sets):
    S={k:T[k] for k in sets}
    sig={k:S[k][S[k].padj<0.05] for k in S}
    genes=set().union(*[set(v.index) for v in sig.values()])
    out=[]
    for g in genes:
        sg=[np.sign(S[k].loc[g,"lfc"]) for k in S if g in sig[k].index]
        if len(sg)>=2 and (all(s>0 for s in sg) or all(s<0 for s in sg)): out.append(g)
    return out
print("\nGenes significant (padj<0.05) with the same sign in >=2 of 4 missions:")
for lab,sets in [("NASA tables as published",["244_NASA_F30vG30","515_NASA_FvG","421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"]),
                 ("re-analysis, all samples",["244_py_all","515_py_all","421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"]),
                 ("re-analysis, 244 T1 + 515 F7F8F9 excluded",["244_py_exclT1","515_py_exclF7F8F9","421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"])]:
    g=replicated(sets); print(f"  {lab}: {len(g)}")
    # only counting pairs that don't involve 244/515 (i.e. 421 & 289) as a reference of 'clean' replication
clean=replicated(["421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"]); print("  421 & 289 only (neither has affected samples):",len(clean))
# do 244/515 signals replicate in clean missions, with and without?
for lab,k in [("244 NASA","244_NASA_F30vG30"),("244 py all","244_py_all"),("244 py excl T1","244_py_exclT1"),("515 NASA","515_NASA_FvG"),("515 py all","515_py_all"),("515 py excl F7F8F9","515_py_exclF7F8F9")]:
    s=T[k][T[k].padj<0.05]; 
    for ref in ("421_NASA_FvG","289_NASA_MHU1_uG_vs_GC"):
        R_=T[ref]; both=s.index.intersection(R_.index[R_.padj<0.05]); same=(np.sign(s.loc[both,"lfc"])==np.sign(R_.loc[both,"lfc"])).sum()
        print(f"  {lab}: sig={len(s)}; also sig in {ref[:3]}: {len(both)} ({same} same sign)")
