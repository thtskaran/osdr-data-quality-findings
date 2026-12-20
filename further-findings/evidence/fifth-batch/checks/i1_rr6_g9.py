import warnings; warnings.filterwarnings("ignore")
import sys
sys.path.insert(0,"fifth-batch/checks")
from common import *
CK=ROOT+"/fifth-batch/checks/"
Y=["Ddx3y","Eif2s3y","Kdm5d","Uty","Zfy1","Zfy2","Usp9y","Sry"]; ESC=["Kdm6a","Kdm5c","Eif2s3x","Ddx3x"]
allrows=[]
for n,tis in [(243,"skin"),(244,"thymus"),(245,"liver"),(246,"spleen"),(247,"colon"),(248,"lung")]:
    D=f"{ROOT}/data/OSD-{n}/GLDS-{n}_rna_seq_"
    sm=pd.read_csv(D+"differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL").SYMBOL
    C=pd.read_csv(D+"RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",index_col=0)
    sy=sm.reindex(C.index); cpm=C/C.sum(0)*1e6
    g=lambda names: cpm[sy.isin(names).values].sum(0)
    t=pd.DataFrame({"study":f"OSD-{n}","tissue":tis,"xist_cpm":g(["Xist"]),"tsix_cpm":g(["Tsix"]),"Y_cpm":g(Y),"escapee_cpm":g(ESC),"lib_counts":C.sum(0)})
    t["animal"]=[c.split("_")[-1] for c in t.index]; t["arm"]=["LAR" if "_LAR_" in c else ("ISS-T" if "_ISS-T_" in c else "other") for c in t.index]
    t["group"]=[c.split("_")[3] for c in t.index]
    # robust z of log xist among samples of the same study
    lx=np.log2(t.xist_cpm+0.1); t["xist_z"]=(lx-lx.median())/(1.4826*(lx-lx.median()).abs().median())
    allrows.append(t)
A=pd.concat(allrows); A.index.name="column"; A.to_csv(CK+"i1_rr6_sex_markers.csv")
pd.set_option("display.width",250)
print("Per study: median Xist cpm, minimum Xist cpm, number of samples with Xist < 5 cpm, samples with Y > 0.5 cpm")
for (s,tis),d in A.groupby(["study","tissue"]):
    print(s,tis,"n",len(d),"Xist median %.1f min %.2f"%(d.xist_cpm.median(),d.xist_cpm.min()),"| Xist<5:",list(d.index[d.xist_cpm<5].str.replace("Mmus_C57-6T_","")),"| Y>0.5:",list(d.index[d.Y_cpm>0.5].str.replace("Mmus_C57-6T_","")))
print("\nAll G9 columns:"); print(A[A.animal=="G9"][["study","tissue","arm","group","xist_cpm","tsix_cpm","Y_cpm","escapee_cpm","lib_counts","xist_z"]].round(2).to_string())
print("\nAll samples with Xist<5 cpm in any RR-6 study:"); print(A[A.xist_cpm<5][["study","tissue","arm","animal","xist_cpm","Y_cpm","escapee_cpm"]].round(2).to_string())
