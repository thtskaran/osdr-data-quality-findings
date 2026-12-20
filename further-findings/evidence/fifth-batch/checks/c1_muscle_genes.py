import warnings; warnings.filterwarnings("ignore")
# Muscle gene list, fixed rule: mean CPM over three RR-1 muscle studies (OSD-101 gastrocnemius, 103 quadriceps, 104 soleus; RSEM counts)
# >= 30 CPM and >= 20 x (mean CPM over the 121 unflagged OSD-379 liver samples + 1 CPM).
import sys; sys.path.insert(0,"fifth-batch/checks")
from common import *
CK=ROOT+"/fifth-batch/checks/"
def cpm_mean(path, cols=None):
    cs=set(cols or []); C=pd.read_csv(path,index_col=0,usecols=None if cols is None else (lambda c: c=="" or str(c).startswith("Unnamed") or c in cs))
    return (C/C.sum(0)*1e6).mean(1)
sm=symmap("OSD-379","GLDS-379")
sh=pd.read_csv(CK+"a1_shares_osd379.csv",index_col=0)
unfl=list(sh.index[~sh.flag_muscle])
liv=cpm_mean(f"{ROOT}/data/OSD-379/GLDS-379_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",unfl)
mus=pd.concat([cpm_mean(f"{ROOT}/data/OSD-{n}/GLDS-{n}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv") for n in (101,103,104)],axis=1).mean(1)
mus=mus.reindex(liv.index)
sel=(mus>=30)&(mus>=20*(liv+1))
print("muscle genes:",int(sel.sum()))
g=pd.DataFrame({"symbol":sm.reindex(liv.index),"liver_cpm":liv,"muscle_cpm":mus,"is_muscle":sel})
g.to_csv(CK+"c1_muscle_gene_list.csv")
top=g[sel].sort_values("muscle_cpm",ascending=False).head(25); print(top.round(1).to_string())
# how many of the fixed 14 marker genes are in the list
print("14-marker overlap:",g[sel].symbol.isin(SETS["muscle"]).sum(),"of 14")
print("muscle-set share of total muscle CPM captured by list:",)
