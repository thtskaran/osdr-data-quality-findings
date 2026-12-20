import warnings; warnings.filterwarnings("ignore")
import sys
sys.path.insert(0,"fifth-batch/checks")
from common import *
from scipy.stats import spearmanr
CK=ROOT+"/fifth-batch/checks/"
D=ROOT+"/data/OSD-720/GLDS-699_rna_seq_"
sm=pd.read_csv(D+"differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL").SYMBOL
C=pd.read_csv(D+"RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",index_col=0)
st=pd.read_csv(D+"SampleTable_GLbulkRNAseq.csv",index_col=0).condition
rs=pd.read_csv(D+"bulkRNASeq_v2_runsheet.csv").set_index("Sample Name")
sex=rs["Factor Value[Sex]"].reindex(C.columns)
tot=C.sum(0); cpm=C/tot*1e6
sy=sm.reindex(C.index)
def g(names): return cpm[sy.isin(names).values].sum(0)
tab=pd.DataFrame(index=C.columns); tab["sex"]=sex; tab["cond"]=st.reindex(C.columns).values; tab["lib_counts"]=tot
tab["Xist"]=g(["Xist"]); tab["Tsix"]=g(["Tsix"])
Y=["Ddx3y","Eif2s3y","Kdm5d","Uty","Zfy1","Zfy2","Usp9y","Sry"]
for n in Y: tab[n]=g([n])
tab["Ychr_sum"]=g(Y)
for n in ["Kdm6a","Kdm5c","Eif2s3x","Ddx3x","Utx"]: tab[n]=g([n])
tab["X_escapee_sum"]=g(["Kdm6a","Kdm5c","Eif2s3x","Ddx3x"])
# heart markers
for k,gs in {"heart_cardiomyocyte":["Myh6","Myh7","Tnnt2","Actc1","Myl2","Myl3","Nppa","Nppb","Pln","Tnni3","Ryr2","Mb","Ckmt2"],"skeletal":SETS["muscle"],"liver":["Alb","Apoa1","Ttr","Serpina1a","Fgb"],"blood":SETS["blood"],"adipose":SETS["adipose"],"kidney":SETS["kidney"]}.items():
    tab[k+"_cpm"]=g(gs)
# X-chromosome expression requires chromosome annotation: not in tables; use Xist-independent X genes list known
Xg=["Pgk1","Hprt","G6pdx","Atrx","Mecp2","Gla","Cybb","Ar","Dmd","Fmr1","Rbbp7","Tfe3","Idh3g","Ogt","Hcfc1","Cul4b","Ube2a","Rps6ka3","Pdha1","Ddx3x"]
tab["Xlinked_sample_cpm"]=g(Xg)
qc=pd.read_csv(D+"qc_metrics_GLbulkRNAseq.csv").set_index("sample")
for c in ["read_depth","rrna_contamination","gene_detected_gt10","gene_detected_gt10_pct","raw_percent_duplicates_f","raw_percent_gc_f","raw_quality_score_mean_f","trimmed_percent_duplicates_f"]:
    if c in qc: tab[c]=qc[c].reindex(tab.index)
extra=[c for c in qc.columns if any(k in c for k in ("align","map","unique","assigned","exonic","intron","intergenic","genebody","rseqc"))]
for c in extra[:12]: tab[c]=qc[c].reindex(tab.index)
tab["genes_cpm_gt1"]=(cpm>1).sum(0)
# similarity of each sample to others (Spearman on log CPM of genes with mean cpm>5)
L=np.log2(cpm[cpm.mean(1)>5]+1)
cor=L.corr(method="spearman").copy(); a=cor.to_numpy().copy(); np.fill_diagonal(a,np.nan); cor=pd.DataFrame(a,index=cor.index,columns=cor.columns)
tab["median_corr_to_others"]=cor.median(); tab["max_corr_to_other"]=cor.max(); tab["best_match"]=cor.idxmax()
tab.to_csv(CK+"h1_osd720_table.csv")
pd.set_option("display.width",250); pd.set_option("display.max_columns",60)
S="GSM8394999"
print("extra qc cols:",extra[:12])
print("Female samples, sex markers:"); print(tab[tab.sex=="Female"][["cond","Xist","Ychr_sum","X_escapee_sum","Kdm6a","Eif2s3x","Ddx3x","Kdm5c","Xlinked_sample_cpm"]].round(2).to_string())
print("Male summary:"); print(tab[tab.sex=="Male"][["Xist","Ychr_sum","X_escapee_sum","Xlinked_sample_cpm"]].describe().round(2).to_string())
print("\nSAMPLE vs others:")
cols=[c for c in tab.columns if c not in ("sex","cond","best_match")]
f=tab[tab.sex=="Female"].drop(index=S); m=tab[tab.sex=="Male"]
r=pd.DataFrame({"sample":tab.loc[S,cols],"female_median":f[cols].median(),"female_min":f[cols].min(),"female_max":f[cols].max(),"male_median":m[cols].median()}); print(r.round(3).to_string())
print("best match of sample:",tab.loc[S,"best_match"],tab.loc[S,"max_corr_to_other"])
print(pd.crosstab(tab.cond,tab.sex))
# rank of the sample among females on key quality metrics
for c in ["lib_counts","gene_detected_gt10","genes_cpm_gt1","median_corr_to_others","heart_cardiomyocyte_cpm","raw_percent_duplicates_f","read_depth"]:
    if c in tab: print(c,"rank among 30 females (1=lowest):",int(f[c].lt(tab.loc[S,c]).sum())+1)
