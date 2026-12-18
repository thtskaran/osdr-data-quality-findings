# Shared-GSM arrays: OSD-147/OSD-205 (Arabidopsis ATH1) and OSD-14/OSD-15 (P. aeruginosa), matched through the GSM id in the array file name
import pandas as pd,numpy as np,re,glob
def load(n):
    f=glob.glob(f'data/OSD-{n}/*array_normalized_expression*.csv')[0]
    h=pd.read_csv(f,nrows=0).columns.tolist()
    key='ProbesetID' if 'ProbesetID' in h else 'ProbeName'
    ann={'ENSEMBL','TAIR','SYMBOL','GENENAME','REFSEQ','ENTREZID','STRING_id','GOSLIM_IDS','ProbesetID','ProbeUID','ProbeName','count_ENSEMBL_mappings','count_SYMBOL_mappings','count_gene_mappings','gene_mapping_source','LOCUSTAG','ORF'}
    sc=[c for c in h if c not in ann and not c.startswith('count_')]
    df=pd.read_csv(f,usecols=[key]+sc).drop_duplicates(key).set_index(key)
    rs=pd.read_csv(glob.glob(f'data/OSD-{n}/*runsheet*.csv')[0])
    m={}
    for s,fn in zip(rs['Sample Name'],rs['Array Data File Name']):
        g=re.search(r'(GSM\d+)',fn+' '+s); 
        if g: m[g.group(1)]=s
    return df,m
for a,b in ((147,205),(14,15)):
    A,ma=load(a);B,mb=load(b);sh=sorted(set(ma)&set(mb));print(f"OSD-{a} vs OSD-{b}: shared GSM {len(sh)}")
    common=A.index.intersection(B.index)
    for g in sh:
        ca=[c for c in A.columns if c==ma[g] or c.replace('.','-')==ma[g]] or [ma[g]]
        cb=[c for c in B.columns if c==mb[g]] or [mb[g]]
        try:
            x=A.loc[common,ca[0]].values.astype(float);y=B.loc[common,cb[0]].values.astype(float)
            ok=~(np.isnan(x)|np.isnan(y))
            # compare to best other sample in B
            allr=[np.corrcoef(x[ok],B.loc[common,c].values.astype(float)[ok])[0,1] for c in B.columns]
            print(g,ma[g],mb[g],'r same-GSM',round(np.corrcoef(x[ok],y[ok])[0,1],5),'exactly equal frac',round(float((x[ok]==y[ok]).mean()),3),'| best r over all B samples',round(max(allr),5))
        except Exception as e: print(g,'error',e)
