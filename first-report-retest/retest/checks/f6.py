import gzip, pandas as pd, io, numpy as np
p='downloads/m.gz'
L=gzip.open(p,'rt').read().split('\n')
meta=[l for l in L if l.startswith('!Sample_characteristics')][:6]
for m in meta: print(m[:200])
i=[k for k,l in enumerate(L) if l.startswith('!series_matrix_table_begin')][0]; j=[k for k,l in enumerate(L) if l.startswith('!series_matrix_table_end')][0]
x=pd.read_csv(io.StringIO('\n'.join(L[i+1:j])),sep='\t',index_col=0)
print(x.shape)
xi=x.loc['A_52_P113537']; dd=x.loc['A_51_P402994']
gap=(xi-dd); print('female-like',int((gap>0).sum()),'male-like',int((gap<0).sum()),'min|gap|',round(gap.abs().min(),2),'xist range',xi.min(),xi.max())
print(np.sort(gap.values).round(1))
