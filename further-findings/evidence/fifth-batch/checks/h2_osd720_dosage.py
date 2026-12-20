import warnings; warnings.filterwarnings("ignore")
import sys
sys.path.insert(0,"fifth-batch/checks")
from common import *
D=ROOT+"/data/OSD-720/GLDS-699_rna_seq_"
CK=ROOT+"/fifth-batch/checks/"
sm=pd.read_csv(D+"differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL").SYMBOL
C=pd.read_csv(D+"RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",index_col=0)
tab=pd.read_csv(CK+"h1_osd720_table.csv",index_col=0)
cpm=C/C.sum(0)*1e6
# reference: 1500 genes with mean CPM 20-300 and lowest CV across all samples excluding sex-linked ones
sy=sm.reindex(C.index); excl=sy.isin(["Xist","Tsix","Ddx3y","Eif2s3y","Kdm5d","Uty","Kdm6a","Kdm5c","Eif2s3x","Ddx3x"]).values
mu=cpm.mean(1); cv=cpm.std(1)/mu
ref=(mu>20)&(mu<300)&(~excl); idx=cv[ref].sort_values().index[:1500]
refmed=cpm.loc[idx].median(0)
for n in ["Kdm6a","Kdm5c","Eif2s3x","Ddx3x"]:
    tab[n+"_rel"]=cpm[(sy==n).values].sum(0)/refmed
tab["escapee_rel"]=sum(tab[n+"_rel"] for n in ["Kdm6a","Kdm5c","Eif2s3x","Ddx3x"])/4
S="GSM8394999"
fe=tab[(tab.sex=="Female")&(tab.index!=S)]; ma=tab[tab.sex=="Male"]
print("escapee mean relative expression (4 genes /1500-gene reference median)")
for k,v in {"females (29)":fe,"males (30)":ma}.items(): print(k,"mean %.3f sd %.3f min %.3f max %.3f"%(v.escapee_rel.mean(),v.escapee_rel.std(),v.escapee_rel.min(),v.escapee_rel.max()))
print(S,"%.3f"%tab.loc[S,"escapee_rel"],"| z vs females %.1f, z vs males %.1f"%((tab.loc[S,"escapee_rel"]-fe.escapee_rel.mean())/fe.escapee_rel.std(),(tab.loc[S,"escapee_rel"]-ma.escapee_rel.mean())/ma.escapee_rel.std()))
for n in ["Kdm6a","Kdm5c","Eif2s3x","Ddx3x"]:
    print(n,"sample %.3f female mean %.3f male mean %.3f"%(tab.loc[S,n+"_rel"],fe[n+"_rel"].mean(),ma[n+"_rel"].mean()))
print("females with escapee_rel below the sample:",int((fe.escapee_rel<tab.loc[S,"escapee_rel"]).sum()),"of 29; males above the sample:",int((ma.escapee_rel>tab.loc[S,"escapee_rel"]).sum()),"of 30")
tab.to_csv(CK+"h2_osd720_dosage.csv")
