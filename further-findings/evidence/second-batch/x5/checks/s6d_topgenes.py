# S6 exploratory: which genes distinguish the flagged samples (unbiased by panels)
import pandas as pd, numpy as np, warnings
warnings.filterwarnings("ignore")
sym=pd.read_csv("data/OSD-515/GLDS-515_rna_seq_differential_expression_GLbulkRNAseq.csv",usecols=["ENSEMBL","SYMBOL"]).drop_duplicates("ENSEMBL").set_index("ENSEMBL")["SYMBOL"]
def top(osd,f,group,label,n=45):
    x=pd.read_csv(f"data/OSD-{osd}/{f}",index_col=0); x.index=[str(i).strip('"') for i in x.index]
    L=np.log2(x+1); cols=[c for c in L.columns if any(c.endswith(g) or g in c for g in group)]
    others=[c for c in L.columns if c not in cols]
    base=L[others].median(axis=1); d=(L[cols].mean(axis=1)-base)
    ok=(x[others].median(axis=1)<50)|(d>2)   # any gene
    t=d.sort_values(ascending=False).head(n)
    print(f"\n== {label}: samples {cols}\n   top {n} genes by log2 excess over median of the other samples (symbol: excess / log2 level in the group)")
    print("   "+"; ".join(f"{sym.get(i,i)}:{t[i]:.1f}/{L.loc[i,cols].mean():.1f}" for i in t.index))
    # also fraction of 'excess' mass
top("515","GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["FLT_F7","FLT_F8","FLT_F9"],"OSD-515 flight F7,F8,F9")
top("515","GLDS-515_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["GC_G2","GC_G7","VIV_V7"],"OSD-515 G2,G7,V7")
top("512","GLDS-512_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["FLT_F5"],"OSD-512 F5")
top("512","GLDS-512_rna_seq_Normalized_Counts_GLbulkRNAseq.csv",["FLT_F7","GC_G1_techrep1","GC_G1_techrep2","GC_G9","VIV_V1","VIV_V4","VIV_V5"],"OSD-512 liver-flagged (F7,G1,G9,V1,V4,V5)")
