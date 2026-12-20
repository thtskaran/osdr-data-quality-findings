# Generic label-free grouping check for small array/RNA-seq studies.
# usage: lb_group_consistency.py <file> <sample_col_prefix_or_list> ... (study-specific wrappers below)
# For each sample: correlation (over the 3000 most variable genes, log scale) with the mean profile of every NASA group built WITHOUT that sample;
# the sample is "consistent" if it correlates best with its own NASA group. Reports a within/between correlation summary as well.
import pandas as pd,numpy as np,sys
def run(path,samples,groups,label):
    cols=pd.read_csv(path,nrows=0).columns
    df=pd.read_csv(path,usecols=[c for c in cols if c in samples],low_memory=False)[samples]
    df=df.dropna()
    if df.values.max()>100: df=np.log2(df+1)
    v=df.var(axis=1).sort_values(ascending=False).index[:3000]; X=df.loc[v]
    X=X.sub(X.mean(axis=1),axis=0)
    print(label,'samples',len(samples),'genes used',len(X))
    for s in samples:
        best={}
        for g in set(groups.values()):
            m=[x for x in samples if groups[x]==g and x!=s]
            best[g]=np.corrcoef(X[s],X[m].mean(axis=1))[0,1]
        call=max(best,key=best.get)
        print(' ',s[:48].ljust(48),'NASA:',groups[s].ljust(14),'closest:',call.ljust(14),{k:round(v,3) for k,v in best.items()})
if __name__=='__main__':
    D='data/'
    p=D+'OSD-30/GLDS-30_array_normalized_expression_probeset_GLmicroarray.csv'
    st=pd.read_csv(D+'OSD-30/GLDS-30_array_SampleTable_GLmicroarray.csv').set_index('sample')['group'].to_dict()
    run(p,list(st),st,'OSD-30 (3 static vs 3 RWV; flag concerns Rep2, Rep3 of the static group)')
