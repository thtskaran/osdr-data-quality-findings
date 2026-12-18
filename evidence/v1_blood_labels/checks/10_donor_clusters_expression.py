# Expression-only recovery of donor groups among the 50 raw arrays of GSE8917 (labels and scan metadata NOT used until the final comparison).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
from scipy.spatial.distance import squareform
from vlib import *
Q=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_Q.pkl'); sym=pd.read_pickle('external/verification/v1_blood_labels/parsed/raw8917_sym.pkl')
T=pd.read_csv('research_notes/NASA record verification/v1_blood_labels/checks/09_raw152_per_array.csv',index_col=0)
Qs=Q.loc[:,T.index]
ds=T.dose_score
sexg=T.sex_by_genes
# remove sex-linked genes & dose effect: residualise each probe on dose score (linear+quadratic) and a global time-free design; keep within-sex analysis.
bad_sym={'XIST','TSIX','RPS4Y1','RPS4Y2','DDX3Y','ZFY','EIF1AY','CYorf15A','CYorf15B','UTY','SMCY','USP9Y','NLGN4Y','TMSB4Y','PRKY','TBL1Y','AMELY','SRY'}
keep=~sym.isin(bad_sym).values
M=Qs.values[keep]
res={}
def residualise(Mx,dsx):
    D=np.column_stack([np.ones(len(dsx)),dsx,dsx**2]); beta=np.linalg.lstsq(D,Mx.T,rcond=None)[0]
    return Mx-(D@beta).T
out_rows=[]
for sx in ['female','male']:
    idx=np.where(sexg.values==sx)[0]
    Mx=M[:,idx]; R=residualise(Mx,ds.values[idx])
    # top variable probes by residual variance
    v=R.var(1); top=np.argsort(v)[-3000:]
    C=np.corrcoef(R[top].T); D=1-C
    Z=linkage(squareform(D,checks=False),'average')
    cl=fcluster(Z,5,'maxclust')
    for i,g in zip(idx,cl): out_rows.append((T.index[i],sx,g))
    # within vs between mean correlation by scan-date set
    print(sx,'cluster sizes',np.bincount(cl)[1:])
cl=pd.DataFrame(out_rows,columns=['gsm','sex_genes','expr_cluster']).set_index('gsm')
cl['scan_day']=T.scan_date.str.slice(0,10).reindex(cl.index)
cl['barcode']=T.barcode.reindex(cl.index)
cl['label_block']=T.rep.astype(str).radd('rep').reindex(cl.index)+'_'+T.time_label.astype(str).reindex(cl.index)+'h'
cl['dose_label']=T.dose_label.reindex(cl.index)
pd.set_option('display.width',200)
print(cl.sort_values(['sex_genes','expr_cluster']).to_string())
cl.to_csv('research_notes/NASA record verification/v1_blood_labels/checks/10_expression_only_clusters.csv')
