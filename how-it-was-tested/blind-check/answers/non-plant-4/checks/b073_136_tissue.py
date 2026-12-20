# B073 (OSD-512 adrenal) and B136 (OSD-464 lung): fraction of counts from genes specific to other tissues.
# Marker sets fixed BEFORE running (mouse symbols). Score = sum of normalized counts of the set / sum of all normalized counts.
# Validation: the two studies are each other's negative control (adrenal samples should score high on adrenal and low on lung, lung samples the reverse).
# Flag rule fixed before running: a sample is "off-tissue" if for any non-target set its fraction exceeds both
#  (a) 5x the median of that set across the study's samples (floor 1e-5) and (b) 0.001 (0.1% of counts), i.e. clear excess over the cohort;
#  and the target-tissue fraction is reported alongside.
import pandas as pd,numpy as np
S={
'adrenal':['Star','Cyp11a1','Cyp11b1','Cyp11b2','Cyp21a1','Nr5a1','Mc2r','Mrap','Th','Pnmt','Dbh','Chga','Scarb1','Hsd3b1','Akr1b7','Cyp17a1'],
'lung':['Sftpc','Sftpb','Sftpa1','Sftpd','Scgb1a1','Scgb3a2','Ager','Hopx','Napsa','Lamp3','Foxj1','Lyz1','Cldn18','Aqp5'],
'skeletal_muscle':['Acta1','Ckm','Myh4','Myh1','Myh2','Tnnt3','Tnni2','Mylpf','Myl1','Actn3','Pvalb','Tcap','Atp2a1','Mb'],
'heart':['Myh6','Myh7','Nppa','Nppb','Myl7','Myl4','Tnnt2','Actc1','Myl2','Myl3','Tnni3','Ryr2'],
'liver':['Alb','Apoa1','Apoa2','Apoh','Fga','Fgb','Fgg','Ahsg','Serpina1a','Serpina1b','Mup3','Cyp2e1','Ttr','Tf','Apob','Hp'],
'pancreas':['Prss2','Cela1','Cela2a','Cela3b','Cpa1','Cpa2','Ctrb1','Pnlip','Cel','Try4','Try5','Cpb1','Ins1','Ins2','Gcg'],
'brain':['Snap25','Syt1','Mbp','Plp1','Gfap','Gad1','Slc17a7','Stmn2','Camk2a'],
'skin_epithelium':['Krt5','Krt14','Krt10','Krt1','Lor','Flg','Krt15','Krt17'],
'kidney':['Umod','Slc34a1','Lrp2','Kap','Slc12a1','Nphs1','Nphs2','Aqp2'],
'intestine':['Vil1','Cdx2','Fabp2','Fabp1','Apoa4','Lct','Muc2','Defa24'],
}
rows=[]
for osd,name in ((512,'adrenal'),(464,'lung')):
    de=pd.read_csv(f'data/OSD-{osd}/GLDS-{osd}_rna_seq_differential_expression_GLbulkRNAseq.csv',usecols=['ENSEMBL','SYMBOL'])
    sym=de.drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    df=pd.read_csv(f'data/OSD-{osd}/GLDS-{osd}_rna_seq_Normalized_Counts_GLbulkRNAseq.csv',index_col=0)
    tot=df.sum(axis=0)
    ids={k:[e for e in df.index if sym.get(e) in v] for k,v in S.items()}
    for k,v in ids.items(): print(osd,k,'genes found',len(v),'of',len(S[k]))
    for s in df.columns:
        r={'osd':osd,'target':name,'sample':s}
        for k,v in ids.items(): r[k]=float(df.loc[v,s].sum()/tot[s])
        rows.append(r)
out=pd.DataFrame(rows)
out.to_csv('blind-check/answers/non-plant-4/checks/b073_136_marker_fractions.csv',index=False)
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
# validation: classification adrenal vs lung by adrenal-lung score
out['sc']=np.log10(out.adrenal+1e-6)-np.log10(out.lung+1e-6)
for o,g in out.groupby('osd'):
    print('OSD',o,'adrenal-minus-lung log10 score min/median/max',g.sc.min().round(2),g.sc.median().round(2),g.sc.max().round(2))
v=out.copy(); v['pred']=np.where(v.sc>0,'adrenal','lung'); print('validation error rate (adrenal vs lung by sign of score):',(v.pred!=v.target).mean(),'of',len(v))
sets=[k for k in S]
for o,g in out.groupby('osd'):
    tgt=g.target.iloc[0]
    print('\n=== OSD',o,tgt,'median fractions'); print(g[sets].median().to_string())
    flags=[]
    for k in sets:
        if k==tgt: continue
        med=max(g[k].median(),1e-5)
        for _,r in g.iterrows():
            if r[k]>5*med and r[k]>0.001: flags.append((r['sample'],k,round(r[k],5),round(r[k]/med,1)))
    print('flagged (set, fraction, fold over median):'); [print(' ',f) for f in flags]
    print('target fraction per sample (min/median/max):',g[tgt].min().round(4),g[tgt].median().round(4),g[tgt].max().round(4))
    print(g[['sample',tgt]+[k for k in sets if k!=tgt]].round(5).to_string())
