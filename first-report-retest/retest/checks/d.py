import pandas as pd, numpy as np, glob
D='data/'
# D1
a=pd.read_csv(D+'OSD-46/GLDS-46_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
b=pd.read_csv(D+'OSD-320/GLDS-320_array_normalized_expression_probeset_GLmicroarray.csv',low_memory=False)
print('D1 shapes',a.shape,b.shape)
sa=[c for c in a.columns if c.startswith('GSM')]; sb=[c for c in b.columns if c.startswith('GSM')]
print(sa[:3],sb[:3],len(sa),len(sb))
na=[c[:-2] if c.endswith('_1') else c for c in sa]; nb=[c[:-2] if c.endswith('_1') else c for c in sb]
print('suffix _1 in 46:',sum(c.endswith('_1') for c in sa),' in 320:',sum(c.endswith('_1') for c in sb))
print(a.columns[:10].tolist())
a2=a.copy(); a2.columns=[c[:-2] if c in sa and c.endswith('_1') else c for c in a.columns]
b2=b.copy(); b2.columns=[c[:-2] if c in sb and c.endswith('_1') else c for c in b.columns]
common=[c for c in a2.columns if c in b2.columns and c.startswith('GSM')]
print('common sample cols',len(common))
k=a2.columns[0]
print('same index',a2[k].equals(b2[k]),'values equal exactly',np.array_equal(a2[common].values,b2[common].values),'max abs diff',np.nanmax(np.abs(a2[common].values-b2[common].values)))
# Counts identity
def cnt(osd,glds):
    return pd.read_csv(D+f'OSD-{osd}/GLDS-{glds}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
for (o1,g1,o2,g2) in [(193,193,218,218),(218,218,281,281),(313,313,314,314)]:
    try:
        x=cnt(o1,g1); y=cnt(o2,g2)
    except Exception as e:
        print(o1,o2,'ERR',e); continue
    gi=x.index.intersection(y.index)
    res=[]
    for cx in x.columns:
        for cy in y.columns:
            eq=(x.loc[gi,cx].values==y.loc[gi,cy].values).mean()
            if eq>0.5: res.append((cx,cy,round(eq,4),int((x.loc[gi,cx].values!=y.loc[gi,cy].values).sum())))
    print(o1,o2,'columns',x.shape[1],y.shape[1],'pairs >50% equal:',len(res),'fully identical:',sum(1 for r in res if r[3]==0))
    for r in res:
        if r[3]>0: print('   not identical',r)
# 720/825 raw md5
def md5s(f): 
    d=pd.read_csv(f,sep='\t',header=None); return d
r1=pd.read_csv(glob.glob(D+'OSD-720/*raw_md5sum*')[0],sep=r'\s+',header=None); r2=pd.read_csv(glob.glob(D+'OSD-825/*raw_md5sum*')[0],sep=r'\s+',header=None)
print('720/825 md5 entries',len(r1),len(r2),'shared md5',len(set(r1[0])&set(r2[0])))
print(r1.head(3).to_string())
e=pd.read_csv(D+'OSD-246/GLDS-246_rna_seq_differential_expression_rRNArm_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']); print(e[e.ENSEMBL=='ENSMUSG00000118841'])
