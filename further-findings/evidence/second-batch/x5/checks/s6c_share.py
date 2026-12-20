# S6 second pass (declared AFTER seeing the first-pass scores of s6_contam.py / s6b_genes.py, BEFORE computing these numbers):
# a relative-to-median score cannot say "substantial" (it flags trace amounts). Use read fractions instead:
#   share_T(sample) = [sum of panel-T RSEM counts / total counts] / [same ratio averaged over clean reference samples of tissue T]
# marker genes are kept per tissue only if their read fraction in the tissue is >= 30x the maximum fraction in any other reference tissue.
# criterion fixed now:  "substantial" = estimated share >= 10 % of reads;  "trace" = 1-10 %.   thymic identity: T-cell panel share < 50 % of clean thymus.
import pandas as pd, numpy as np, warnings
warnings.filterwarnings("ignore")
R="data/OSD-%s/"
sym=pd.read_csv(R%"515"+"GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
inv={s:e for e,s in sym.items() if isinstance(s,str)}
cand={
 "skeletal_muscle":["Acta1","Ckm","Myh4","Myh1","Myh2","Tnnt3","Tnni2","Tnnc2","Mylpf","Myl1","Pvalb","Atp2a1","Actn3","Tnnt1","Tnni1","Myoz1","Mb","Des","Casq1","Eno3","Pgam2","Cox6a2","Srl","Ttn","Neb","Myh7"],
 "heart":["Myh6","Nppa","Nppb","Myl7","Myl4","Tnnt2","Tnni3","Myl2","Myl3","Actc1","Ryr2","Pln","Myl9","Mybpc3","Hspb7","Ankrd1","Fabp3","Cox6a2","Cox7a1","Ckmt2"],
 "liver":["Alb","Apoa1","Apoa2","Apoc3","Ttr","Fgb","Fga","Fgg","Ahsg","Apoh","Serpina1a","Serpina1b","Serpina1c","Mup3","Mup20","Cyp2e1","Cyp3a11","Fabp1","Rbp4","Hpx","Trf","Orm1","Apob"],
 "lung":["Sftpc","Sftpb","Sftpa1","Sftpd","Scgb1a1","Scgb3a2","Ager","Lamp3","Napsa","Hopx","Cldn18","Sftpa1"],
 "kidney":["Umod","Slc34a1","Nphs1","Nphs2","Lrp2","Slc12a1","Kap","Aqp2","Podxl","Slc12a3","Gatm","Pax8"],
 "adrenal":["Cyp11b1","Star","Cyp11a1","Cyp11b2","Nr5a1","Mc2r","Dbh","Pnmt","Th","Cyp21a1","Mrap","Scarb1","Hsd3b6","Akr1b7"],
 "thymus_Tcell":["Cd3e","Cd8a","Cd4","Rag1","Dntt","Ptcra","Cd8b1","Cd3g","Cd3d","Rag2","Tcf7","Themis","Rorc"],
 "spleen":["Cd79a","Cd79b","Ms4a1","Cd19","Hba-a1","Hbb-bs","Hbb-bt","Hba-a2"],
}
refs={"skeletal_muscle":[("576","GLDS-570"),("665","GLDS-604"),("666","GLDS-605"),("770","GLDS-673")],
 "heart":[("580","GLDS-573"),("599","GLDS-596")],"liver":[("463","GLDS-463")],"lung":[("464","GLDS-464")],"kidney":[("513","GLDS-513")],
 "adrenal":[("161","GLDS-161"),("98","GLDS-98")],"thymus_Tcell":[("421","GLDS-421"),("244","GLDS-244")],"spleen":[("506","GLDS-506")]}
def rsem(osd,g):
    f=R%osd+(f"{g}_rna_seq_RSEM_Unnormalized_Counts.csv" if g=="GLDS-573" else f"{g}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv")
    x=pd.read_csv(f,index_col=0); x.index=[str(i).strip('"') for i in x.index]; return x
allids=sorted({inv[g] for p in cand.values() for g in p if g in inv})
def frac(x):  # per-gene read fraction for candidate genes
    return x.reindex(allids).fillna(0).div(x.sum(axis=0),axis=1)
reffrac={}
for t,l in refs.items():
    fr=pd.concat([frac(rsem(o,g)) for o,g in l],axis=1); reffrac[t]=fr
mean_ref=pd.DataFrame({t:f.mean(axis=1) for t,f in reffrac.items()})
valid={}
print("== validated marker genes per tissue (fraction in own tissue >= 30x max in other reference tissues)")
for t,genes in cand.items():
    ids=[inv[g] for g in dict.fromkeys(genes) if g in inv]
    keep=[]
    for i in ids:
        oth=mean_ref.loc[i,[c for c in mean_ref.columns if c!=t]].max()
        own=mean_ref.loc[i,t]
        if own>1e-5 and own>=30*max(oth,1e-9): keep.append(i)
    valid[t]=keep
    print(f"  {t:16s} {len(keep):2d}/{len(ids)}: "+",".join(sym[i] for i in keep))
panel_ref={t:mean_ref.loc[v,t].sum() for t,v in valid.items() if len(v)>=3}
print("== panel read fraction in pure tissue:",{t:round(float(v),4) for t,v in panel_ref.items()})
def shares(osd,g,label):
    x=rsem(osd,g); fr=frac(x)
    out=pd.DataFrame({t:fr.loc[valid[t]].sum(axis=0)/panel_ref[t] for t in panel_ref})
    out.insert(0,"study",label); return out
res=pd.concat([shares("515","GLDS-515","OSD-515 thymus"),shares("512","GLDS-512","OSD-512 adrenal")])
res.index=[i.replace("RR23_TMS_","").replace("RR23_ADR_","") for i in res.index]
res.to_csv("second-batch/x5/checks/s6c_shares.csv")
pd.set_option("display.width",250)
for st,own in (("OSD-515 thymus","thymus_Tcell"),("OSD-512 adrenal","adrenal")):
    d=res[res.study==st].drop(columns="study")
    print(f"\n== {st}: estimated share of reads from each tissue panel (1.00 = as in the pure tissue). Own-tissue column: {own}")
    print((d*100).round(1).to_string())
    for_t=[c for c in d.columns if c!=own]
    flagged=d[(d[for_t]>=0.10).any(axis=1)]
    print("\n  samples with >=10% of reads from a foreign tissue:",", ".join(f"{i}[{','.join(c for c in for_t if flagged.loc[i,c]>=0.10)}]" for i in flagged.index) or "none")
# negative control: the same panels on clean reference studies of other tissues (max foreign share per tissue)
print("\n== negative control: foreign shares in reference studies (clean tissue)")
rows=[]
for t,l in refs.items():
    for o,g in l:
        s=shares(o,g,f"{t}:{o}").drop(columns="study")
        for_t=[c for c in s.columns if c!=t]
        mx=s[for_t].max(axis=1)
        rows.append((f"{t}:{o}",len(s),int((mx>=0.10).sum()),float(mx.max()),s[for_t].idxmax(axis=1)[mx.idxmax()]))
print(pd.DataFrame(rows,columns=["reference","n_samples","n_with_foreign>=10%","max_foreign_share","which"]).round(3).to_string(index=False))
