# L4: for each of the 11 non-plant weak-consistency studies, find the sample that makes NASA's fold changes and group means disagree,
# then test it for mislabelling (nearest-centroid), tissue/sex markers, library QC.
# Rule fixed before looking: OUTLIER = the sample whose removal (leave-one-out, group means recomputed) most raises
# r = Pearson(NASA log2FC, log2((meanA+1)/(meanB+1))) over genes with both group means >= 10, for the weak pair of that study.
import sys, glob, re, numpy as np, pandas as pd
from scipy import stats
R='data/'; OUT='third-batch/checks/'
W=pd.read_csv('<internal working file, not published>')
studies={'OSD-245':'245','OSD-426':'426','OSD-247':'247','OSD-464':'464','OSD-512':'512','OSD-540':'540','OSD-511':'511','OSD-397':'397','OSD-255':'255','OSD-525':'525'}
SEX_M=['Xist','Tsix']; SEX_Y=['Ddx3y','Kdm5d','Eif2s3y','Uty']
tissue={'liver':['Alb','Apoa1','Ttr','Serpina1a','Apoc3'],'colon':['Car1','Muc2','Krt20','Vil1','Cdx2','Epcam'],
 'retina':['Rho','Sag','Pde6a','Rcvrn','Gnat1','Crx','Nrl'],'lung':['Sftpc','Sftpb','Scgb1a1','Ager','Hopx'],
 'cerebellum':['Pcp2','Cbln1','Gabra6','Calb1','Car8'],'adrenal':['Cyp11b1','Star','Th','Pnmt','Cyp11b2'],
 'mammary':['Csn2','Wap','Lalba','Krt18','Krt5','Elf5'],'muscle':['Acta1','Myh4','Myh1','Ckm','Tnnt3'],'optic_nerve':['Mbp','Plp1','Mog','Opalin'],
 'blood':['Hba-a1','Hbb-bs','Hbb-bt','Alas2'],'heart':['Myh6','Tnnt2','Nppa'],'brain_neuron':['Snap25','Syt1','Gfap'],'immune':['Ptprc','Cd3e','Cd19','Lyz2']}
HUM={'XIST':'Xist','DDX3Y':'Ddx3y','KDM5D':'Kdm5d','UTY':'Uty','RPS4Y1':'Rps4y1','ACTA1':'Acta1','MYH2':'Myh1','MYH7':'Myh7','CKM':'Ckm'}
res=[];lines=[]
def P(*a):
    s=' '.join(str(x) for x in a); print(s); lines.append(s)
for study,glds in studies.items():
    d=R+f'OSD-{study.split("-")[1]}/'
    de_f=glob.glob(d+f'GLDS-{glds}_rna*differential_expression_GLbulkRNAseq.csv')[0]
    st=pd.read_csv(glob.glob(d+f'GLDS-{glds}_rna_seq_SampleTable_GLbulkRNAseq.csv')[0]); st.columns=['sample','group']
    mang=lambda x: re.sub(r'[^A-Za-z0-9_.]','.',x)
    lab={mang(x):x for x in set(W[W.study==study].a)|set(W[W.study==study].b)}
    st['group']=[lab.get(g,g) for g in st['group']]; grp=dict(zip(st['sample'],st['group']))
    hdr=pd.read_csv(de_f,nrows=0).columns
    scols=[c for c in hdr if c in grp]
    de=pd.read_csv(de_f,usecols=['ENSEMBL','SYMBOL']+scols+[c for c in hdr if c.startswith('Log2fc_')])
    w=W[(W.study==study)&(W.r_both_ge10<0.9)]
    P('\n=====',study,'samples in table',len(scols),'groups',st.group.nunique(),'weak pairs',len(w))
    q=pd.read_csv(glob.glob(d+f'GLDS-{glds}_rna_seq_qc_metrics_GLbulkRNAseq.csv')[0]).set_index('sample') if glob.glob(d+f'GLDS-{glds}_rna_seq_qc_metrics_GLbulkRNAseq.csv') else None
    cnt=pd.read_csv(glob.glob(d+f'GLDS-{glds}_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv')[0],index_col=0)
    cnt=cnt[[c for c in cnt.columns if c in grp]]
    sym=de.drop_duplicates('ENSEMBL').set_index('ENSEMBL').SYMBOL
    cs=cnt.copy(); cs['sym']=sym.reindex(cs.index).values
    cpm=cnt/cnt.sum()*1e6
    symup={s.upper():e for e,s in sym.items() if isinstance(s,str)}
    def cpm_of(g):
        e=symup.get(g.upper()); return cpm.loc[e] if e in cpm.index else None
    lib=cnt.sum()
    # per-sample feature table
    F=pd.DataFrame(index=cnt.columns); F['group']=[grp[c] for c in F.index]; F['lib_size_M']=lib/1e6
    if q is not None:
        for k in ('uniquely_mapped_percent','pct_assigned','gene_detected_gt10_pct','rrna_contamination','rin','read_depth'):
            if k in q.columns: F[k]=q[k].reindex(F.index)
    lc=np.log2(cpm+1); top=lc.loc[cpm.mean(axis=1).sort_values(ascending=False).index[:5000]]
    corr=top.corr(method='spearman')
    own=[];near=[]
    for s in F.index:
        g=F.loc[s,'group']; same=[c for c in F.index if c!=s and F.loc[c,'group']==g]
        own.append(corr.loc[s,same].mean() if same else np.nan)
        cen={gg:corr.loc[s,[c for c in F.index if c!=s and F.loc[c,'group']==gg]].mean() for gg in F.group.unique() if [c for c in F.index if c!=s and F.loc[c,'group']==gg]}
        near.append(max(cen,key=cen.get) if cen else g)
    F['mean_rho_to_own_group']=own; F['nearest_group_by_rho']=near; F['nearest_is_own']=F.nearest_group_by_rho==F.group
    F['rho_z_vs_all']=(F.mean_rho_to_own_group-F.mean_rho_to_own_group.mean())/F.mean_rho_to_own_group.std()
    # markers
    for k,genes in {**{'sexY':SEX_Y,'xist':SEX_M},**tissue}.items():
        vals=[cpm_of(g) for g in genes]; vals=[v for v in vals if v is not None]
        if vals: F['m_'+k]=np.log2(sum(vals)+1) if k in('sexY','xist') else np.log2(sum(vals)/len(vals)+1)
    # leave-one-out on each weak pair
    for r in w.itertuples():
        a,b=r.a,r.b
        sa=[s for s in scols if grp[s]==a]; sb=[s for s in scols if grp[s]==b]
        lfc=de[f'Log2fc_({a})v({b})'].values.astype(float)
        XA=de[sa].values.astype(float); XB=de[sb].values.astype(float)
        def rr(XA,XB):
            ma,mb=XA.mean(1),XB.mean(1); rec=np.log2((ma+1)/(mb+1)); e=np.isfinite(rec)&np.isfinite(lfc)&(ma>=10)&(mb>=10)
            return np.corrcoef(rec[e],lfc[e])[0,1]
        base=rr(XA,XB); loo=[(rr(np.delete(XA,i,1),XB),s) for i,s in enumerate(sa)]+[(rr(XA,np.delete(XB,i,1)),s) for i,s in enumerate(sb)]
        loo.sort(reverse=True)
        # genes with the biggest disagreement and which sample drives the group mean
        ma,mb=XA.mean(1),XB.mean(1); rec=np.log2((ma+1)/(mb+1)); dis=np.abs(rec-lfc); ok=(ma>=10)&(mb>=10)&np.isfinite(dis)
        idx=np.argsort(-np.where(ok,dis,-1))[:30]
        drv=[]
        for i in idx:
            for X,ss in ((XA,sa),(XB,sb)):
                sh=X[i]/max(X[i].sum(),1e-9)
                if sh.max()>0.5 and len(ss)>2: drv.append(ss[int(sh.argmax())])
        from collections import Counter
        cdrv=Counter(drv).most_common(3)
        P(f'pair [{a}] v [{b}] n={len(sa)}/{len(sb)} r={base:.3f}; best LOO {[(round(x,3),s) for x,s in loo[:3]]}; sample dominating mean for the 30 most discordant genes: {cdrv}')
        res.append(dict(study=study,a=a,b=b,n_a=len(sa),n_b=len(sb),r=base,best_loo_sample=loo[0][1],best_loo_r=loo[0][0],second=loo[1][1],second_r=loo[1][0],driver_counts=str(cdrv),r_loo_improvement=loo[0][0]-base))
    # print features of flagged samples + robust z of markers
    zc=[c for c in F.columns if c.startswith('m_')]
    Z=(F[zc]-F[zc].median())/ (F[zc].apply(lambda x:(x-x.median()).abs().median())*1.4826+0.05)
    F2=F.copy()
    for c in zc: F2['z_'+c[2:]]=Z[c]
    F2.to_csv(OUT+f'l4_features_{study}.csv')
    flag=set(x['best_loo_sample'] for x in res if x['study']==study)|set(F.index[(F.rho_z_vs_all<-2.5)|(~F.nearest_is_own)])
    show=['group','lib_size_M']+[k for k in ('uniquely_mapped_percent','pct_assigned','gene_detected_gt10_pct','rrna_contamination') if k in F.columns]+['mean_rho_to_own_group','rho_z_vs_all','nearest_group_by_rho']
    P('library/QC medians:',F[[k for k in show if k not in('group','nearest_group_by_rho')]].astype(float).median().round(2).to_dict())
    P('flagged samples (LOO outlier, low similarity, or nearest group differs from label):')
    for s in sorted(flag):
        mk={c[2:]:round(float(Z.loc[s,c]),1) for c in zc if abs(Z.loc[s,c])>=4}
        P('  ',s,'|',{k:(round(float(F.loc[s,k]),3) if k not in('group','nearest_group_by_rho') else F.loc[s,k]) for k in show},'| marker robust-z>=4:',mk)
pd.DataFrame(res).to_csv(OUT+'l4_outliers_summary.csv',index=False)
open(OUT+'l4_outliers.out','w').write('\n'.join(lines))
