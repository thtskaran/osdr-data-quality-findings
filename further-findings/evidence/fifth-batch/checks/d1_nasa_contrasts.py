import warnings; warnings.filterwarnings("ignore")
import sys; sys.path.insert(0,"fifth-batch/checks")
from common import *
import re
CK=ROOT+"/fifth-batch/checks/"
f=ROOT+"/data/OSD-379/GLDS-379_rna_seq_differential_expression_GLbulkRNAseq.csv"
hdr=pd.read_csv(f,nrows=0).columns
padj_cols=[c for c in hdr if c.startswith("Adj.p.value_")]
lfc_cols=[c for c in hdr if c.startswith("Log2fc_")]
print(len(padj_cols),len(lfc_cols))
mus=pd.read_csv(CK+"c1_muscle_gene_list.csv",index_col=0).is_muscle
parts_p=[];parts_l=[];ids=[]
for ch in pd.read_csv(f,usecols=["ENSEMBL"]+padj_cols+lfc_cols,chunksize=8000):
    ids.append(ch.ENSEMBL.values); parts_p.append(ch[padj_cols].values.astype(np.float32)); parts_l.append(ch[lfc_cols].values.astype(np.float32))
ids=np.concatenate(ids); P=np.vstack(parts_p); L=np.vstack(parts_l)
ismus=mus.reindex(ids).fillna(False).values.astype(bool)
st=pd.read_csv(ROOT+"/data/OSD-379/GLDS-379_rna_seq_SampleTable_GLbulkRNAseq.csv",index_col=0).condition
norm=lambda x: re.sub(r"\.+",".",re.sub(r"[^A-Za-z0-9]",".",x)).strip(".")
st=st.map(norm)
sh=pd.read_csv(CK+"a1_shares_osd379.csv",index_col=0)
nfl=sh.flag_muscle.reindex(st.index)
grp=pd.DataFrame({"n":st.value_counts(),"flagged":nfl.groupby(st).sum()})
grp.to_csv(CK+"d1_groups.csv"); print(grp.to_string())
rows=[]
for pc,lc in zip(padj_cols,lfc_cols):
    m=re.match(r"Adj.p.value_\((.*)\)v\((.*)\)$",pc); a,b=m.groups()
    ka,kb=[norm(x) for x in (a,b)]
    j=padj_cols.index(pc); p=P[:,j]; sig=(p<0.05)
    ga=(st==ka).sum(); gb=(st==kb).sum()
    fa=int(nfl[st==ka].sum()); fb=int(nfl[st==kb].sum())
    rows.append(dict(A=a,B=b,nA=ga,nB=gb,flagA=fa,flagB=fb,n_sig=int(sig.sum()),n_sig_muscle=int((sig&ismus).sum()),
        n_sig_muscle_up_in_A=int((sig&ismus&(L[:,j]>0)).sum()),n_sig_muscle_up_in_B=int((sig&ismus&(L[:,j]<0)).sum())))
r=pd.DataFrame(rows); r.to_csv(CK+"d1_nasa_contrasts.csv",index=False)
print(len(r),"contrasts; with flagged sample in a group:",int(((r.flagA+r.flagB)>0).sum()))
print("total sig",r.n_sig.sum(),"sig muscle",r.n_sig_muscle.sum())
