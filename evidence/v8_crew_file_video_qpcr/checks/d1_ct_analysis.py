import re, sys, numpy as np, pandas as pd, openpyxl
from scipy import stats
BASE='<project>/'
E=BASE+'external/verification/v8_crew_file_video_qpcr/d/'
def load_wat():
    wb=openpyxl.load_workbook(E+'OSD970_WAT.xlsx',read_only=True,data_only=True); ws=wb.worksheets[0]
    rows=[list(r) for r in ws.iter_rows(values_only=True)]
    return pd.DataFrame(rows[1:],columns=rows[0])
def load_bat(): return pd.read_csv(BASE+'data/OSD-969/GLDS-789_RT-PCR_BAT_Ct-values.csv',encoding='utf-8-sig')
def parse_paper(table_no):
    t=open(E+'wong.txt').read()
    i=[m.start() for m in re.finditer(f'Table {table_no}\\. Gene array',t)][0]
    seg=t[i:i+6000]; seg=seg.split('Fold change P < Symbol Fold change P <')[1].split('Open in a new tab')[0].replace('−','-').replace('- ','-')
    out={}
    for m in re.finditer(r'([A-Z][A-Za-z0-9]+)(?: [ab])? (-?\d+\.?\d*) (<?\s?0\.\d+)',seg): out[m.group(1)]=float(m.group(2))
    return out
HK=['Actb','B2m','Gapdh','Gusb','Hsp90ab1']
def prep(df):
    df=df.copy(); sym=df['Symbol']
    cols=[c for c in df.columns if c not in('Position','Symbol')]
    X=df[cols].apply(pd.to_numeric,errors='coerce'); X.index=sym.values
    return X,cols
def analyse(name,df,table_no):
    X,cols=prep(df); gr=np.array(['G' if c.startswith('Ground') else 'F' for c in cols])
    print('\n'+'='*30,name,'samples: ground',(gr=='G').sum(),'flight',(gr=='F').sum(),'rows',X.shape[0])
    print('symbols not genes (controls etc):',[s for s in X.index if not re.match(r'^[A-Z][a-z0-9]+$',str(s))])
    print('HK present:',[h for h in HK if h in X.index],'; undetermined/NaN cells: %d of %d'%(X.isna().sum().sum(),X.size))
    print('NaN by gene (genes with any NaN):',X.isna().sum(axis=1)[X.isna().sum(axis=1)>0].to_dict())
    hk=[h for h in HK if h in X.index]
    genes=[s for s in X.index if s not in hk and re.match(r'^[A-Z][a-z0-9]+$',str(s))]
    # per-gene group Ct stats
    rows=[]
    for s in X.index:
        g=X.loc[s,gr=='G'].dropna(); f=X.loc[s,gr=='F'].dropna()
        if len(g)>2 and len(f)>2:
            rows.append((s,len(g),len(f),g.mean(),f.mean(),f.mean()-g.mean(),stats.ttest_ind(f,g,equal_var=False).pvalue))
    P=pd.DataFrame(rows,columns=['gene','nG','nF','CtG','CtF','dCt_F_minus_G','p_welch']).set_index('gene')
    P['isHK']=P.index.isin(hk)
    print('\nHK genes per group (mean Ct, flight - ground, Welch p):'); print(P[P.isHK].round(3).to_string())
    nh=P[~P.isHK]
    print('\nAll non-HK genes (n=%d): median dCt(F-G)=%.3f, mean=%.3f, IQR=[%.3f, %.3f]'%(len(nh),nh.dCt_F_minus_G.median(),nh.dCt_F_minus_G.mean(),nh.dCt_F_minus_G.quantile(.25),nh.dCt_F_minus_G.quantile(.75)))
    print('fraction of non-HK genes with later Ct in flight: %.3f'%((nh.dCt_F_minus_G>0).mean()))
    hk_shift=P[P.isHK].dCt_F_minus_G
    print('percentile rank of each HK shift within the non-HK distribution:',{h:round(float((nh.dCt_F_minus_G<v).mean()),2) for h,v in hk_shift.items()})
    # per-sample level
    ps=pd.DataFrame({'group':gr,'HK_mean_all5':X.loc[hk].mean(axis=0).values,'Gusb_Actb':X.loc[[h for h in ['Gusb','Actb'] if h in X.index]].mean(axis=0).values,
        'median_other_genes':X.loc[genes].median(axis=0).values,'mean_other_genes':X.loc[genes].mean(axis=0).values,'n_nan':X.isna().sum(axis=0).values},index=cols)
    print('\nPer-sample:'); print(ps.round(2).to_string())
    for c in ['HK_mean_all5','Gusb_Actb','median_other_genes','mean_other_genes']:
        a=ps[ps.group=='G'][c]; b=ps[ps.group=='F'][c]
        print('%-20s ground %.2f +/- %.2f  flight %.2f +/- %.2f  diff %.2f  Welch p=%.4f  MWU p=%.4f  perm p=%.4f'%(c,a.mean(),a.std(),b.mean(),b.std(),b.mean()-a.mean(),stats.ttest_ind(b,a,equal_var=False).pvalue,stats.mannwhitneyu(b,a).pvalue,stats.permutation_test((b.values,a.values),lambda x,y:x.mean()-y.mean(),n_resamples=20000,random_state=1).pvalue))
    # difference between HK shift and shift of other genes, per sample
    d=(ps.HK_mean_all5-ps.median_other_genes)
    print('HK mean minus median other genes (per-sample): ground %.2f flight %.2f  Welch p=%.4f'%(d[ps.group=='G'].mean(),d[ps.group=='F'].mean(),stats.ttest_ind(d[ps.group=='F'],d[ps.group=='G'],equal_var=False).pvalue))
    d2=(ps.Gusb_Actb-ps.median_other_genes)
    print('Gusb/Actb mean minus median other genes: ground %.2f flight %.2f  Welch p=%.4f'%(d2[ps.group=='G'].mean(),d2[ps.group=='F'].mean(),stats.ttest_ind(d2[ps.group=='F'],d2[ps.group=='G'],equal_var=False).pvalue))
    # fold changes under normalisations
    norm={}
    norm['A_paper_Gusb+Actb']=X.loc[['Gusb','Actb']].mean(axis=0)
    norm['B_all5HK']=X.loc[hk].mean(axis=0)
    norm['C_median_all_genes(nonHK,Ct<35)']=X.loc[genes].where(X.loc[genes]<35).median(axis=0)
    norm['D_mean_all_genes(nonHK)']=X.loc[genes].mean(axis=0)
    norm['E_none(raw Ct)']=pd.Series(0.0,index=cols)
    ref=pd.DataFrame({k:v for k,v in norm.items()})
    res={}
    for k in ref:
        dd=X.sub(ref[k],axis=1)
        lfc={}; pv={}
        for s in genes:
            g=dd.loc[s,gr=='G'].dropna(); f=dd.loc[s,gr=='F'].dropna()
            if len(g)>2 and len(f)>2:
                lfc[s]=-(f.mean()-g.mean()); pv[s]=stats.ttest_ind(f,g,equal_var=False).pvalue
        res[k]=pd.DataFrame({'log2FC':pd.Series(lfc),'p':pd.Series(pv)})
    summ=[]
    for k,r in res.items():
        summ.append((k,len(r),r.log2FC.median(),(r.log2FC>0).mean(),(r.log2FC>np.log2(1.5)).sum(),(r.log2FC<-np.log2(1.5)).sum(),(r.p<0.05).sum(),((r.p<0.05)&(r.log2FC>0)).sum(),((r.p<0.05)&(r.log2FC<0)).sum()))
    S=pd.DataFrame(summ,columns=['normalisation','n_genes','median_log2FC','frac_up','n_FC>1.5','n_FC<-1.5','n_p<.05','n_p<.05_up','n_p<.05_down']); print('\nNormalisation sensitivity (flight vs ground, genes excl. HK):'); print(S.round(3).to_string())
    # paper table compare
    pap=parse_paper(table_no)
    A=res['A_paper_Gusb+Actb']; A['FC']=np.where(A.log2FC>=0,2**A.log2FC,-(2**-A.log2FC))
    cmp=pd.DataFrame({'paper':pd.Series(pap)}).join(A[['FC']]).dropna()
    # paper reports -1 for tiny negative; treat sign
    print('\nPaper Table %d genes parsed: %d; matched to my reproduction: %d'%(table_no,len(pap),len(cmp)))
    print('Spearman(paper FC, mine) = %.3f ; Pearson on signed log = %.3f ; median |mine/paper| ratio = %.3f'%(stats.spearmanr(cmp.paper,cmp.FC)[0],np.corrcoef(np.sign(cmp.paper)*np.log2(cmp.paper.abs().clip(lower=1)),np.sign(cmp.FC)*np.log2(cmp.FC.abs().clip(lower=1)))[0,1],np.median(np.abs(cmp.FC/cmp.paper).replace([np.inf],np.nan).dropna())))
    top=['Ucp1','Cdkn1a','Dio2','Fasn','Slc2a4','Srebf1','Acacb','Gata3','Shh','Cfd','Ppargc1a','Cdk4','Adipoq','Bmp2']
    tab=pd.DataFrame({'paper_FC':pd.Series(pap)}).join(pd.DataFrame({k:np.where(r.log2FC>=0,2**r.log2FC,-(2**-r.log2FC)) for k,r in res.items()},index=res['A_paper_Gusb+Actb'].index))
    print(tab.loc[[t for t in top if t in tab.index]].round(2).to_string())
    P.to_csv(BASE+f'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d1_{name}_per_gene_dCt.csv')
    ps.to_csv(BASE+f'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d1_{name}_per_sample.csv')
    tab.to_csv(BASE+f'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d1_{name}_FC_by_normalisation.csv')
    return X,gr,P,ps
analyse('OSD970_WAT',load_wat(),2)
analyse('OSD969_BAT',load_bat(),1)
