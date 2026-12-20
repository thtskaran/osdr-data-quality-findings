import pandas as pd, numpy as np
R="data/OSD-29/"
d=pd.read_csv(R+"GLDS-29_array_normalized_expression_probeset_GLmicroarray.csv")
cols=[c for c in d.columns if c.startswith("Mmus")]
print(d.shape)
mk=["Alpl","Bglap","Bglap2","Bglap3","Ibsp","Sp7","Dmp1","Spp1","Mepe","Phex","Col1a1","Runx2","Dlx5","Msx2","Fgf23","Sost","Cdh11","Mmp13","Ifitm5","Tnfrsf11b"]
sub=d[d.SYMBOL.isin(mk)].groupby("SYMBOL")[cols].mean()
pd.set_option("display.width",250); pd.set_option("display.max_columns",30)
sub.columns=[c.replace("Mmus_C57-6CR_BMSC_","") for c in cols]
print(sub.round(2))
# osteo score: mean of z-scored markers (genes in the list with strong expression)
X=d[cols].copy(); X.columns=sub.columns
# data-driven: osteo-induced vs not by NASA labels, find top genes consistent across the 4 pairs... then correlation of columns
print("\ncolumn correlation matrix (probeset-level, NASA columns)")
print(X.corr().round(4))
