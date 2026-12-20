# S6: foreign-tissue content of OSD-515 (RR-23 thymus) and OSD-512 (RR-23 adrenal), from DESeq2-normalised count tables.
# PRE-REGISTERED (written before any sample score was computed):
#   panel score S(sample) = mean over panel genes of log2((x+1)/(m+1)), x = sample normalised count, m = median over the study's samples.
#   a sample is FLAGGED for a panel if S >= 3.0 (8-fold on average) AND >= 60% of the panel genes are >= 2-fold above their study median.
#   a panel is USABLE only if its specificity ratio in clean reference tissues is >= 30
#     (specificity = median over panel genes of [mean normalised count in the panel's own tissue] / [highest mean over the other reference tissues]).
#   thresholds are not to be changed after looking; if changed this will be stated below in the output.
import pandas as pd, numpy as np, glob, os, sys, warnings
warnings.filterwarnings("ignore")
R="data/OSD-%s/"
sym=pd.read_csv(R%"515"+"GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
inv={}
for e,s in sym.items():
    if isinstance(s,str): inv.setdefault(s,e)
panels={
 "skeletal_muscle":["Acta1","Myh4","Myh1","Myh2","Tnnt3","Tnni2","Mylpf","Myl1","Pvalb","Atp2a1","Tnnc2","Actn3","Ckm"],
 "heart":["Myh6","Nppa","Nppb","Myl7","Myl4","Tnnt2","Tnni3","Myl2","Myl3","Actc1","Myl9"][:10],
 "liver":["Alb","Apoa1","Apoa2","Ttr","Serpina1a","Fgb","Fga","Ahsg","Apoh","Apoc3"],
 "lung":["Sftpc","Sftpb","Sftpa1","Sftpd","Scgb1a1","Ager","Lamp3"],
 "kidney":["Umod","Slc34a1","Nphs1","Nphs2","Lrp2","Slc12a1","Kap","Aqp2","Podxl"],
 "adrenal":["Cyp11b1","Star","Cyp11a1","Cyp11b2","Nr5a1","Mc2r","Dbh","Pnmt","Th"],
 "thymus_lymphoid":["Cd3e","Cd8a","Cd4","Rag1","Dntt","Ptcra","Cd8b1","Cd3g","Foxn1"],
 "brain":["Gfap","Snap25","Mbp","Plp1","Syt1","Gad1","Slc17a7"],
}
refs={ # tissue -> list of (osd, counts file)
 "skeletal_muscle":[("576","GLDS-570_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),("665","GLDS-604_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),("666","GLDS-605_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),("770","GLDS-673_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "heart":[("580","GLDS-573_rna_seq_Normalized_Counts.csv"),("599","GLDS-596_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "liver":[("463","GLDS-463_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "lung":[("464","GLDS-464_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "kidney":[("513","GLDS-513_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "adrenal":[("161","GLDS-161_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),("98","GLDS-98_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "thymus_lymphoid":[("421","GLDS-421_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"),("244","GLDS-244_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "brain":[("561","GLDS-556_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
 "spleen":[("506","GLDS-506_rna_seq_Normalized_Counts_GLbulkRNAseq.csv")],
}
allg=sorted({inv[g] for p in panels.values() for g in p if g in inv})
def load(osd,f):
    x=pd.read_csv((R%osd)+f,index_col=0)
    x.index=[str(i).strip('"') for i in x.index]
    return x.reindex(allg)
tissue_mean={}
for t,lst in refs.items():
    ms=[]
    for osd,f in lst:
        x=load(osd,f); ms.append(x.mean(axis=1))
    tissue_mean[t]=pd.concat(ms,axis=1).mean(axis=1)
tm=pd.DataFrame(tissue_mean)
print("== specificity of panels in clean reference tissues (reference studies: "+", ".join(f"{t}:{[o for o,_ in l]}" for t,l in refs.items())+")")
usable={}
for p,genes in panels.items():
    ids=[inv[g] for g in genes if g in inv]
    others=[t for t in tm.columns if t!=p]
    spec=(tm.loc[ids,p]+1)/(tm.loc[ids,others].max(axis=1)+1)
    med=float(spec.median()); usable[p]=med>=30
    print(f"  {p:16s} genes={len(ids):2d}  median specificity ratio={med:8.1f}  min={spec.min():7.1f}  usable={usable[p]}")
def score(osd,f,label):
    x=load(osd,f); x=x.dropna(how="all")
    m=x.median(axis=1)
    out=[]
    for p,genes in panels.items():
        if not usable[p]: continue
        ids=[inv[g] for g in genes if g in inv and inv[g] in x.index]
        lr=np.log2((x.loc[ids]+1).div(m.loc[ids]+1,axis=0))
        S=lr.mean(axis=0); frac=(lr>=1).mean(axis=0)
        # rough share: median over genes of (x - m)/ref_tissue_mean
        ref=tm.loc[ids,p]
        share=((x.loc[ids].sub(m.loc[ids],axis=0)).div(ref+1,axis=0)).median(axis=0)
        for s in x.columns: out.append((label,s,p,round(S[s],2),round(frac[s],2),round(share[s],4),bool(S[s]>=3.0 and frac[s]>=0.6)))
    return pd.DataFrame(out,columns=["study","sample","panel","S","frac_genes_2x","approx_share_of_reads","FLAGGED"])
res=pd.concat([score("515","GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv","OSD-515 thymus"),score("512","GLDS-512_rna_seq_Normalized_Counts_GLbulkRNAseq.csv","OSD-512 adrenal")])
res.to_csv("second-batch/x5/checks/s6_scores.csv",index=False)
print("\n== FLAGGED (S>=3.0 and >=60% genes >=2x)")
print(res[res.FLAGGED].to_string(index=False))
print("\n== highest S per study and panel (not flagged)")
print(res[~res.FLAGGED].sort_values("S",ascending=False).groupby("study").head(8).to_string(index=False))
# negative control: the same rules on clean reference studies of other tissues should flag nothing for foreign panels
print("\n== negative control: flags raised in reference studies (own panel excluded)")
nc=[]
for t,lst in refs.items():
    for osd,f in lst:
        r=score(osd,f,f"{t}:{osd}")
        r=r[(r.panel!=t)&r.FLAGGED]
        nc.append(r)
nc=pd.concat(nc)
print(nc.to_string(index=False) if len(nc) else "none")
