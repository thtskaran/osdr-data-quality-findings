"""Controls for the V7-I method on OSD-714 (RNA-seq counts) and OSD-3 (microarray): the genuine table must show ~100% sign agreement
for strong genes; a negated Log2fc column (positive control for detection) must show ~0%; a wrong-pair column (mislabel) must show chance-level agreement."""
import re, numpy as np, pandas as pd
R='<project>/data/'
def run(study,de,norm,st,is_count):
    d=R+study+'/'
    des=pd.read_csv(d+de,low_memory=False)
    nm=pd.read_csv(d+norm,low_memory=False)
    st=pd.read_csv(d+st)
    key=[c for c in ('ENSEMBL','ProbeUID','ProbesetID') if c in des.columns and c in nm.columns]
    if is_count: nm=nm.set_index(nm.columns[0]); des=des.set_index(des.columns[0]); X=nm.reindex(des.index)
    else: X=nm
    cons=[c for c in des.columns if c.startswith('Log2fc_')]
    out=[]
    def grp(g):
        ids=st[st.iloc[:,1].isin({g,re.sub(r'[^\w.]','.',g),'('+g+')'})].iloc[:,0].tolist()
        return [i for i in ids if i in X.columns]
    def gm(g): return X[grp(g)].mean(axis=1).values
    res={}
    for c in cons[:6]:
        a,b=re.match(r'Log2fc_\((.*)\)v\((.*)\)$',c).groups()
        ma,mb=gm(a),gm(b)
        dd=np.log2((ma+1)/(mb+1)) if is_count else ma-mb
        L=des[c].values
        m=np.isfinite(dd)&np.isfinite(L)&(np.abs(dd)>=(1 if is_count else .5))&((np.minimum(ma,mb)>=10) if is_count else True)
        ag=lambda v: (np.sign(v[m])==np.sign(dd[m])).mean()
        other=des[cons[(cons.index(c)+7)%len(cons)]].values  # a different contrast (mislabel)
        out.append((c[:60],int(m.sum()),round(ag(L),4),round(ag(-L),4),round(ag(other),4)))
    return out
for args in [('OSD-714','GLDS-638_rna_seq_differential_expression_GLbulkRNAseq.csv','GLDS-638_rna_seq_Normalized_Counts_GLbulkRNAseq.csv','GLDS-638_rna_seq_SampleTable_GLbulkRNAseq.csv',True),
             ('OSD-3','GLDS-3_array_differential_expression_GLmicroarray.csv','GLDS-3_array_normalized_expression_probeset_GLmicroarray.csv','GLDS-3_array_SampleTable_GLmicroarray.csv',False)]:
    print(args[0]); print('contrast | n strong | agree (genuine) | agree (negated = positive control for detection) | agree (wrong contrast = mislabel control)')
    for o in run(*args): print(*o,sep=' | ')
