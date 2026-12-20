# Marker share per sample: sum of RSEM expected counts of marker genes / sum of counts of all genes.
# Marker sets and flag thresholds were fixed BEFORE running (see ../stated-before-running.md):
#   flag a sample as "not tissue X" if a foreign-tissue set (liver/muscle/pancreas for liver samples) >= 0.5% of counts
#   (typical clean value in a correct tissue is expected well below 0.1%; validated on OSD-47 liver, OSD-99/101/103 muscle, OSD-100 eye, OSD-102 kidney).
import sys, pandas as pd, numpy as np
ROOT='data/'
SETS={
 'liver':'Alb Apoa1 Apoa2 Apoc3 Apoh Fga Fgb Fgg Ahsg Serpina1a Serpina1b Serpina1c Serpina1e Hp Cyp2e1 Mup3'.split(),
 'muscle':'Acta1 Ckm Myh1 Myh2 Myh4 Myl1 Mylpf Tnnt3 Tnni2 Tnnc2 Actn3 Atp2a1'.split(),
 'pancreas':'Cela1 Cela2a Cela3b Cpa1 Cpa2 Ctrb1 Prss2 Pnlip Pnliprp1 Cel Try4 Try5 Ctrl Cpb1 Pla2g1b Reg1'.split(),
 'eye':'Cryaa Crybb2 Crybb1 Crygs Cryba1 Cryba4 Rho Sag Gnat1 Pde6b Rcvrn'.split(),
}
out=[]
for n in sys.argv[1:]:
    import glob
    cf=glob.glob(f'{ROOT}OSD-{n}/*RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0]
    de=glob.glob(f'{ROOT}OSD-{n}/*differential_expression_GLbulkRNAseq.csv')[0]
    sym=pd.read_csv(de,usecols=[0,1],index_col=0).iloc[:,0]
    sym=sym[~sym.index.duplicated()]
    c=pd.read_csv(cf,index_col=0)
    tot=c.sum()
    s=sym.reindex(c.index)
    res=pd.DataFrame({'study':f'OSD-{n}','total_counts':tot})
    for k,g in SETS.items():
        m=s.isin(g).values
        res[k+'_share']=c[m].sum()/tot
        res[k+'_nfound']=int(m.sum())
    out.append(res.reset_index().rename(columns={'index':'sample'}))
r=pd.concat(out)
r.to_csv('blind-check/answers/non-plant-1/checks/marker_shares_'+'_'.join(sys.argv[1:])+'.csv',index=False)
pd.set_option('display.width',200)
print(r.groupby('study')[[k+'_share' for k in SETS]].describe().T.to_string(float_format=lambda x:'%.5f'%x) if len(sys.argv)>1 else '')
