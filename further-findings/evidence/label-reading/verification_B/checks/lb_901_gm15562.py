import pandas as pd
g=pd.read_csv('downloads/GSE280403_RawCounts.txt.gz',sep='\t',index_col=0)
print(g[g.gene_name.isin(['Gm15562','Fgf21','Bsnd','Gm7097'])])
