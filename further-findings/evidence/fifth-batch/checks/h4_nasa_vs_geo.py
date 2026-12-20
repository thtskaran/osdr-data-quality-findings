import warnings; warnings.filterwarnings("ignore")
import gzip, re, pandas as pd, numpy as np
ROOT="."; X=ROOT+"/downloads"; CK=ROOT+"/fifth-batch/checks/"
title={}; cur=None
for l in gzip.open(X+"GSE272168_family.soft.gz","rt"):
    if l.startswith("^SAMPLE"): cur=l.split("=")[1].strip()
    elif l.startswith("!Sample_title") and cur: title[cur]=l.split("=")[1].strip()
G=pd.read_csv(X+"GSE272168_lv_raw_counts_matrix.tsv.gz",sep="\t",index_col=0)
N=pd.read_csv(ROOT+"/data/OSD-720/GLDS-699_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv",index_col=0)
com=G.index.intersection(N.index); print("common genes",len(com),"of GEO",len(G),"NASA",len(N))
lg=np.log2(G.loc[com]/G.loc[com].sum()*1e6+1); ln=np.log2(N.loc[com]/N.loc[com].sum()*1e6+1)
use=(G.loc[com].sum(1)>2000)&(N.loc[com].sum(1)>2000); lg=lg[use.values]; ln=ln[use.values]; print("genes used",use.sum())
cor=pd.DataFrame({g:[np.corrcoef(ln[n],lg[g])[0,1] for n in ln.columns] for g in lg.columns},index=ln.columns)
rows=[]
for n in ln.columns:
    t=title.get(n); best=cor.loc[n].idxmax(); sec=cor.loc[n].drop(best).max()
    rows.append(dict(nasa=n,geo_title_by_gsm=t,r_with_titled=round(cor.loc[n,t],4) if t in cor.columns else np.nan,best_geo_column=best,r_best=round(cor.loc[n,best],4),r_second=round(sec,4),match=(best==t)))
o=pd.DataFrame(rows); o.to_csv(CK+"h4_nasa_vs_geo.csv",index=False)
print("NASA samples whose best-correlated GEO column is not the one the GSM title names:"); print(o[~o.match].to_string())
print("matching:",int(o.match.sum()),"of",len(o))
# library sizes
print(o[o.nasa.isin(["GSM8394998","GSM8394999"])].to_string())
# library totals: NASA RSEM total vs GEO total for the titled column
tt=pd.DataFrame({"nasa_total":N.sum(0)}); tt["geo_title"]=[title.get(i) for i in tt.index]; tt["geo_total"]=[G[t].sum() if t in G else np.nan for t in tt.geo_title]
print(tt.loc[["GSM8394997","GSM8394998","GSM8394999","GSM8395000"]].to_string())
print("Xist/Y rows: GEO F37, F38 vs NASA 8394998/9 shown in h3 and h1 outputs")
