"""Why do ~0.1% of strong genes in some count tables disagree in sign? Test: replace the arithmetic-mean ratio by the geometric-mean (mean of log2(x+1)) and by the median;
if disagreement collapses, it is the known sensitivity of arithmetic means to outlier samples (DESeq2 fits a negative-binomial GLM and also replaces outliers), not a sign error."""
import numpy as np, pandas as pd, re
R='<project>/data/'
for study,de,norm,st,cs in [('OSD-240','GLDS-240_rna_seq_differential_expression_GLbulkRNAseq.csv','GLDS-240_rna_seq_Normalized_Counts_GLbulkRNAseq.csv','GLDS-240_rna_seq_SampleTable_GLbulkRNAseq.csv',None),
                            ('OSD-248','GLDS-248_rna_seq_differential_expression_GLbulkRNAseq.csv','GLDS-248_rna_seq_Normalized_Counts_GLbulkRNAseq.csv','GLDS-248_rna_seq_SampleTable_GLbulkRNAseq.csv',None)]:
    d=R+study+'/'
    des=pd.read_csv(d+de,low_memory=False); nm=pd.read_csv(d+norm,low_memory=False).set_index('Unnamed: 0' if 'Unnamed: 0' in pd.read_csv(d+norm,nrows=1).columns else pd.read_csv(d+norm,nrows=1).columns[0])
    des=des.set_index(des.columns[0]); X=nm.reindex(des.index)
    st=pd.read_csv(d+st)
    cons=[c for c in des.columns if c.startswith('Log2fc_')]
    print(study,len(cons),'contrasts')
    tot={'arith':[0,0],'geo':[0,0],'median':[0,0]}
    for c in cons:
        a,b=re.match(r'Log2fc_\((.*)\)v\((.*)\)$',c).groups()
        ga=st[st.iloc[:,1]==re.sub(r'[^\w.]','.',a)].iloc[:,0].tolist(); gb=st[st.iloc[:,1]==re.sub(r'[^\w.]','.',b)].iloc[:,0].tolist()
        A=X[ga].values; B=X[gb].values; L=des[c].values
        for name,fa,fb in (('arith',np.log2(A.mean(1)+1),np.log2(B.mean(1)+1)),('geo',np.log2(A+1).mean(1),np.log2(B+1).mean(1)),('median',np.log2(np.median(A,1)+1),np.log2(np.median(B,1)+1))):
            dd=fa-fb; m=np.isfinite(L)&(np.abs(dd)>=1)&(np.minimum(A.mean(1),B.mean(1))>=10)
            tot[name][0]+=int(m.sum()); tot[name][1]+=int((np.sign(L[m])==-np.sign(dd[m])).sum())
    for k,(n,dis) in tot.items(): print('  ',k,'strong',n,'sign disagree',dis,'fraction',round(dis/max(n,1),5))
