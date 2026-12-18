import pandas as pd, numpy as np, glob
d='data/OSD-418/'
print(open(d+'GLDS-418_rna-seq_raw_md5sum.txt').read())
print(open(d+'GLDS-418_rna_seq_SampleTable.csv').read())
r=pd.read_csv(d+'GLDS-418_rna_seq_bulkRNASeq_v1_runsheet.csv'); pd.set_option('display.width',250,'display.max_colwidth',80)
print(r.T.to_string())
for f in ['GLDS-418_rna_seq_Normalized_Counts.csv','GLDS-418_rna_seq_RSEM_Unnormalized_Counts.csv','GLDS-418_rna_seq_STAR_Unnormalized_Counts.csv']:
    x=pd.read_csv(d+f,index_col=0); print('\n',f,x.shape)
    c=list(x.columns); 
    for i in range(len(c)):
        for j in range(i+1,len(c)):
            a,b=x[c[i]],x[c[j]]
            ident=np.array_equal(a.values,b.values); 
            mx=np.abs(a-b).max()
            if ident or np.corrcoef(a,b)[0,1]>0.995: print(c[i],c[j],'identical' if ident else 'near','maxabsdiff',mx,'r',round(np.corrcoef(a,b)[0,1],5))
    print('sums',x.sum().round(1).to_dict())
    print('n nonzero genes',(x>0).sum().to_dict())
