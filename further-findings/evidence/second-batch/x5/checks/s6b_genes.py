# S6 exploratory follow-up (AFTER the pre-registered scan in s6_contam.py): raw log2(normalised count+1) of individual marker genes per sample
import pandas as pd, numpy as np, warnings
warnings.filterwarnings("ignore")
sym=pd.read_csv("data/OSD-515/GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
inv={s:e for e,s in sym.items() if isinstance(s,str)}
def table(osd,f,genes,title):
    x=pd.read_csv(f"data/OSD-{osd}/{f}",index_col=0)
    ids=[inv[g] for g in genes if g in inv]
    t=np.log2(x.loc[ids]+1); t.index=[sym[i] for i in ids]
    t.columns=[c.replace("RR23_TMS_","").replace("RR23_ADR_","") for c in t.columns]
    print("\n==",title,"(log2 normalised count + 1); last column = median over samples")
    t["MEDIAN"]=t.median(axis=1)
    pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
    print(t.round(1).T.to_string())
table("515","GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["Cd3e","Cd8a","Rag1","Dntt","Ptcra","Foxn1","Acta1","Ckm","Myh4","Tnnt3","Mylpf","Myh6","Nppa","Myl7","Tnnt2","Sftpc","Alb","Umod","Ucp1","Adipoq"],"OSD-515 thymus")
table("512","GLDS-512_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["Star","Cyp11a1","Cyp11b1","Nr5a1","Mc2r","Th","Dbh","Pnmt","Alb","Apoa1","Ttr","Fgb","Umod","Slc34a1","Acta1","Ckm","Myh4","Cd3e","Adipoq","Ucp1"],"OSD-512 adrenal")
