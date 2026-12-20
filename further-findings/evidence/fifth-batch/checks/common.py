import pandas as pd, numpy as np
ROOT="."
# Marker sets fixed before computing (symbols; matched to NASA's SYMBOL column)
SETS = {
 "muscle": "Acta1 Ckm Myh1 Myh2 Myh4 Tnnt3 Tnni2 Tnnc2 Mylpf Myl1 Atp2a1 Pvalb Actn3 Casq1".split(),
 "heart": "Myh6 Nppa Myl7 Myl4 Tnnt2 Myl2 Myl3 Actc1 Pln Tnni3".split(),
 "pancreas": "Cela1 Cela2a Cela3b Cpa1 Cpa2 Cpb1 Prss2 Try4 Try5 Pnlip Pnliprp1 Ctrb1 Ctrl Cel Pla2g1b Reg1 Ins1 Ins2 Gcg Clps Amy2a5".split(),
 "kidney": "Umod Slc34a1 Lrp2 Nphs1 Nphs2 Slc12a1 Slc12a3 Kap Aqp2 Cdh16".split(),
 "adipose": "Adipoq Lep Plin1 Cidea Ucp1 Fabp4 Cfd Retn Cidec".split(),
 "blood": "Hba-a1 Hba-a2 Hbb-bs Hbb-bt Hbb-y Alas2 Gypa Car2 Slc4a1 Cd79a Ms4a1 Cd3e Ptprc".split(),
}
def symmap(study_dir, prefix):
    # SYMBOL from the DE table header columns only
    d=pd.read_csv(f"{ROOT}/data/{study_dir}/{prefix}_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"])
    return d.drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
def shares(study_dir, prefix, counts_name="RSEM_Unnormalized_Counts"):
    C=pd.read_csv(f"{ROOT}/data/{study_dir}/{prefix}_rna_seq_{counts_name}_GLbulkRNAseq.csv",index_col=0)
    sm=symmap(study_dir,prefix).reindex(C.index)
    tot=C.sum(0)
    out=pd.DataFrame(index=C.columns)
    for k,g in SETS.items():
        out[k]=100*C[sm.isin(g).values].sum(0)/tot
    out["total_counts"]=tot
    present={k:sorted(set(g)&set(sm.dropna())) for k,g in SETS.items()}
    return C,sm,out,present
def flag(s,thr=0.1):
    med=s.median()
    return (s>10*med)&(s>thr)
