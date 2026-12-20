import pandas as pd, numpy as np, sys
# marker sets fixed before looking at any sample
SETS={
 'skeletal_muscle':['Acta1','Ckm','Myh1','Myh2','Myh4','Tnnt3','Tnni2','Tnnc2','Mylpf','Myl1','Atp2a1','Pvalb','Actn3','Casq1'],
 'heart':['Myh6','Nppa','Myl7','Myl4','Tnnt2','Myl2','Myl3','Actc1','Pln','Tnni3'],
 'pancreas':['Cela1','Cela2a','Cela3b','Cpa1','Cpa2','Cpb1','Prss2','Try4','Try5','Pnlip','Pnliprp1','Ctrb1','Ctrl','Cel','Pla2g1b','Reg1','Ins1','Ins2','Gcg','Clps','Amy2a5'],
 'kidney':['Umod','Slc34a1','Lrp2','Nphs1','Nphs2','Slc12a1','Slc12a3','Kap','Aqp2','Cdh16'],
 'adipose':['Adipoq','Lep','Plin1','Cidea','Ucp1','Fabp4','Cfd','Retn','Cidec'],
}
def run(osd, tag, counts_name='RSEM_Unnormalized_Counts_GLbulkRNAseq'):
    d=f'data/OSD-{osd}/GLDS-{osd}_rna_seq_'
    de=pd.read_csv(d+'differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL']).drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    c=pd.read_csv(d+counts_name+'.csv',index_col=0)
    sym=de.reindex(c.index)
    tot=c.sum()
    out={}
    for k,v in SETS.items():
        m=sym.isin(v).values
        out[k]=c[m].sum()/tot*100
        missing=[g for g in v if g not in set(sym.dropna())]
        if missing: print(osd,k,'symbols absent from table:',missing)
    r=pd.DataFrame(out); r['total_counts']=tot
    # flag: >10x median of the OTHER samples and >0.1% of counted reads
    flag={}
    for k in SETS:
        for s in r.index:
            others=r.drop(s)[k]
            med=others.median()
            if r.loc[s,k]>0.1 and r.loc[s,k]>10*max(med,1e-9):
                flag[(s,k)]=(r.loc[s,k],med)
    return r,flag
if __name__=='__main__':
    pd.set_option('display.width',250)
    for osd in sys.argv[1:]:
        for nm,name in [('RSEM','RSEM_Unnormalized_Counts_GLbulkRNAseq'),('RSEM_rRNArm','RSEM_Unnormalized_Counts_rRNArm_GLbulkRNAseq'),('STAR','STAR_Unnormalized_Counts_GLbulkRNAseq')]:
            try: r,f=run(osd,nm,name)
            except Exception as e: print(osd,nm,'ERR',e); continue
            print('=====',osd,nm,'percent of counted reads'); print(r.round(4).to_string())
            print('median per set:',r.drop(columns='total_counts').median().round(4).to_dict())
            print('FLAGGED:',{k:(round(a,3),round(b,4)) for k,(a,b) in f.items()})
            r.round(5).to_csv(f'third-batch/x6/checks/c34_{osd}_{nm}.csv')
