# B127. Test fixed before running (see ../stated-before-running.md):
#  panels in b127_markers.tsv. share = panel counts / total counts (NASA RSEM expected counts).
#  BAT-like if BAT share >= 1% and > 5x bone share. Spearman of log2(count+1) between GSM4613925/26/27 and GSM4614025/26/27,
#  compared with the same correlation between each of the other mandible samples and their nearest BAT sample.
import pandas as pd, numpy as np, glob
from scipy.stats import spearmanr
R='blind-check/answers/non-plant-1/checks/'
D='data/OSD-457/'
c=pd.read_csv(glob.glob(D+'*RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
m=pd.read_csv(R+'b127_markers.tsv',sep='\t',header=None,names=['panel','sym','id'])
tot=c.sum()
tis=pd.read_csv(D+'GLDS-457_rna_seq_qc_metrics_GLbulkRNAseq.csv',usecols=['sample','tissue']).set_index('sample')['tissue']
rows=[]
for s in c.columns:
    r={'sample':s,'tissue':tis.get(s),'total':tot[s]}
    for p in ['BAT','bone']:
        ids=m[m.panel==p].id.tolist()
        r[p+'_share']=c.loc[[i for i in ids if i in c.index],s].sum()/tot[s]
    rows.append(r)
df=pd.DataFrame(rows); df.to_csv(R+'b127_shares.csv',index=False)
print(df.groupby('tissue')[['BAT_share','bone_share']].agg(['median','min','max']).to_string(float_format=lambda x:'%.5f'%x))
mand=df[df.tissue.str.lower().str.contains('mandib')]
print(mand.to_string(float_format=lambda x:'%.5f'%x))
L=np.log2(c+1)
for a,b in [('GSM4613925','GSM4614025'),('GSM4613926','GSM4614026'),('GSM4613927','GSM4614027')]:
    print(a,'vs',b,'spearman %.4f'%spearmanr(L[a],L[b])[0], ' identical counts:', bool((c[a]==c[b]).all()))
others=[s for s in mand['sample'] if s not in ('GSM4613925','GSM4613926','GSM4613927')]
bats=[s for s in df[df.tissue.str.lower().str.contains('brown')]['sample']]
for s in others[:4]:
    best=max(spearmanr(L[s],L[b])[0] for b in bats)
    print(s,'best spearman vs any BAT sample %.4f'%best)
