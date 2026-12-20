import pandas as pd, numpy as np
d='data/OSD-3/GLDS-3_array_normalized_expression_probeset_GLmicroarray.csv'
df=pd.read_csv(d)
cols=[c for c in df.columns if c.startswith('Dmel')]
print(df.shape,len(cols))
# markers chosen before looking at values
lar=['Lsp1alpha','Lsp1beta','Lsp1gamma','Lsp2','Lcp1','Lcp2','Lcp3','Lcp4','Fbp1']
adu=['Yp1','Yp2','Yp3']
def sel(sym):
    return df[df.SYMBOL==sym]
for s in lar+adu: print(s,len(sel(s)),end='; ')
print()
def sc(names):
    sub=df[df.SYMBOL.isin(names)]
    # one row per gene: max-expressed probeset
    sub=sub.assign(m=sub[cols].mean(axis=1)).sort_values('m').groupby('SYMBOL').tail(1)
    return sub[cols].mean(axis=0), sub
L,sl=sc(lar); A,sa=sc(adu)
print(sl[['SYMBOL']+[]].SYMBOL.tolist(), sa.SYMBOL.tolist())
out=pd.DataFrame({'larval_mean':L,'yolk_mean':A}); out['score']=out.larval_mean-out.yolk_mean
out['call']=np.where(out.score>0,'larva','adult')
out['label_stage']=['larva' if 'Larva' in c else 'adult' for c in out.index]
out['label_group']=['FLT' if '_FLT_' in c else 'GC' for c in out.index]
# which GSM does runsheet attach
rs=pd.read_csv('data/OSD-3/GLDS-3_array_microarray_v0_runsheet.csv')
m=dict(zip(rs['Sample Name'],rs['Array Data File Name'].str.extract(r'(GSM\d+)')[0]))
out['runsheet_file']=[m[i] for i in out.index]
out.index=[i.replace('Dmel_Hml-GAL4-UAS-GFP_wo_','') for i in out.index]
pd.set_option('display.width',250)
print(out.round(2))
print('mismatch stage:',(out.call!=out.label_stage).sum())
out.round(3).to_csv('third-batch/x6/checks/c1_stage_scores_processed_table.csv')
