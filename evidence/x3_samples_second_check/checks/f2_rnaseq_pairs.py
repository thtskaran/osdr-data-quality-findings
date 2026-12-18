import pandas as pd, numpy as np, hashlib, sys
def md5s(s):
    import glob
    f=glob.glob(f'data/OSD-{s}/GLDS-{s}_rna-seq_raw_md5sum*.tsv')[0]
    return pd.read_csv(f,sep='\t',header=None,names=['file','md5']).set_index('file').md5
def cols(s,kind='STAR_Unnormalized_Counts_GLbulkRNAseq'):
    return pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_{kind}.csv',index_col=0)
def runsheet(s):
    r=pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_bulkRNASeq_v2_runsheet.csv'); return r
for a,b in [(193,218),(218,281),(193,281)]:
    print('\n=====',a,b)
    ma,mb=md5s(a),md5s(b)
    sa,sb=set(ma.values),set(mb.values); print('raw fastq md5 listed: n',len(sa),len(sb),' shared md5 values',len(sa&sb))
    ca,cb=cols(a),cols(b)
    print('STAR count tables',ca.shape,cb.shape,'shared gene ids',len(ca.index.intersection(cb.index)))
    g=ca.index.intersection(cb.index)
    A=ca.loc[g]; B=cb.loc[g]
    # exact-match columns
    ha={c:hashlib.md5(A[c].astype('int64').values.tobytes()).hexdigest() for c in A.columns}
    hb={c:hashlib.md5(B[c].astype('int64').values.tobytes()).hexdigest() for c in B.columns}
    inv={v:k for k,v in hb.items()}
    exact=[(c,inv[h]) for c,h in ha.items() if h in inv]
    print('columns with exactly identical STAR counts:',len(exact))
    # best correlation for each col
    from scipy.stats import spearmanr
    La=np.log2(A+1).values; Lb=np.log2(B+1).values
    C=np.corrcoef(La.T,Lb.T)[:La.shape[1],La.shape[1]:]
    best=C.argmax(axis=1); 
    ra=runsheet(a).set_index('Sample Name'); rb=runsheet(b).set_index('Sample Name')
    fa=[c for c in ra.columns if c.startswith('Factor Value')]; fb=[c for c in rb.columns if c.startswith('Factor Value')]
    n_id=0; rows=[]
    for i,c in enumerate(A.columns):
        j=best[i]; d=B.columns[j]; ident=np.array_equal(A[c].values,B[d].values)
        rows.append((c,d,round(C[i,j],5),ident, ' | '.join(str(ra.loc[c,x]) for x in fa), ' | '.join(str(rb.loc[d,x]) for x in fb)))
    df=pd.DataFrame(rows,columns=['A','B','r','identical','A_factors','B_factors'])
    print('columns of',a,'whose best match in',b,'has r>0.9999:',(df.r>0.9999).sum(),' identical:',df.identical.sum(),'of',len(df))
    pd.set_option('display.width',250,'display.max_colwidth',60)
    print(df[df.r>0.99].sort_values('r',ascending=False).head(40).to_string())
