import pandas as pd
R='downloads/'
for c in ['F_vs_G','F_vs_V','G_vs_V']:
    a=pd.read_csv(R+f'576_all_{c}.csv.gz',index_col=0); b=pd.read_csv(R+f'576_excl_V1_{c}.csv.gz',index_col=0)
    sa=set(a.index[a.padj<.05]); sb=set(b.index[b.padj<.05])
    print(c,'all',len(sa),'exclV1',len(sb),'net',len(sb)-len(sa),'gained',len(sb-sa),'lost',len(sa-sb))
