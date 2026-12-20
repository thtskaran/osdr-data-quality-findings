# Consolidation check 2a: OSD-515 foreign-tissue read shares from NASA's current-generation UNNORMALISED counts
# (GLDS-515_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv).
# RULE FIXED BEFORE LOOKING: a sample column is FLAGGED for a foreign set (muscle, heart, liver, airway) if
#   share(set) > 10 x median(share of set over ALL OTHER columns)  AND  share(set) > 0.001 (0.1% of reads).
# share = sum of counts of the set's genes / sum of counts of all genes in that column.
# Thymus set is the tissue's own: reported with ratio to median of others (depletion), not used for flagging.
# Each of the 30 columns is treated on its own (F6, G1, V1 have two technical-replicate columns).
import pandas as pd, numpy as np
R="data/OSD-515/"
cnt=pd.read_csv(R+"GLDS-515_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",index_col=0)
sym=pd.read_csv(R+"GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
sets={
 "muscle":["Acta1","Myh1","Myh2","Myh4","Tnnt3","Ckm","Mylpf"],
 "heart":["Myh6","Tnnt2","Nppa"],
 "liver":["Alb","Apoa1","Ttr"],
 "airway":["Scgb1a1","Sftpc","Krt5"],
 "thymus":["Cd3e","Cd4","Cd8a","Rag1","Ptcra","Themis"],
}
inv={s:e for e,s in sym.items() if isinstance(s,str)}
tot=cnt.sum(axis=0)
rows=[];share={}
for k,g in sets.items():
    miss=[x for x in g if x not in inv or inv[x] not in cnt.index]
    ids=[inv[x] for x in g if x in inv and inv[x] in cnt.index]
    print(k,"genes found",len(ids),"of",len(g),"missing",miss)
    share[k]=cnt.loc[ids].sum(axis=0)/tot
S=pd.DataFrame(share); S["total_counts"]=tot
out=S.copy()
for k in sets:
    med=[]
    for s in S.index:
        med.append(S.loc[S.index!=s,k].median())
    out[k+"_median_others"]=med
    out[k+"_fold"]=S[k]/np.array(med)
    if k!="thymus":
        out[k+"_FLAG"]=(S[k]>10*np.array(med))&(S[k]>0.001)
flagcols=[c for c in out if c.endswith("_FLAG")]
out["any_FLAG"]=out[flagcols].any(axis=1)
out.to_csv("second-batch/consolidation/checks/c1_osd515_shares.csv")
pd.set_option("display.width",250)
t=(S[list(sets)]*100).round(3); t.columns=[c+" %" for c in t.columns]
t["thy_ratio_to_median"]=(out["thymus_fold"]).round(2)
t["flags"]=[",".join(k.replace("_FLAG","") for k in flagcols if out.loc[s,k]) for s in S.index]
print(t.to_string())
print("\nmedians of others (all columns, %):",{k:round(100*S[k].median(),4) for k in sets})
print("\nFLAGGED:",list(out.index[out.any_FLAG]))
print("total counts min/median/max",tot.min(),tot.median(),tot.max())
