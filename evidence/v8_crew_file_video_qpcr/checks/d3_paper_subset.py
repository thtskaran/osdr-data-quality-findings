# Use the 6+6 sample subset that reproduces the paper's Table 2 (found in d2): ground #33,35,37,38,39,40 ; flight #23,24,26,27,28,29.
import re, numpy as np, pandas as pd, sys
from scipy import stats
BASE='<project>/'
exec(open(BASE+'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d1_ct_analysis.py').read().split("analyse('OSD970_WAT'")[0])
X,cols=prep(load_wat())
G=['Ground ctl #%d'%i for i in (33,35,37,38,39,40)]; F=['Flight #%d'%i for i in (23,24,26,27,28,29)]
HK=['Actb','B2m','Gapdh','Gusb','Hsp90ab1']; genes=[s for s in X.index if s not in HK]
pap=parse_paper(2)
Xs=X[G+F]
print('SUBSET n=%d ground vs %d flight'%(len(G),len(F)))
for h in HK+['Gusb+Actb']:
    v=Xs.loc[['Gusb','Actb']].mean(axis=0) if h=='Gusb+Actb' else Xs.loc[h]
    print('  %-10s ground %.2f flight %.2f shift %.2f  Welch p=%.3f'%(h,v[G].mean(),v[F].mean(),v[F].mean()-v[G].mean(),stats.ttest_ind(v[F],v[G],equal_var=False).pvalue))
med=Xs.loc[genes].median(axis=0)
print('  median Ct of other genes: ground %.2f flight %.2f shift %.2f Welch p=%.3f'%(med[G].mean(),med[F].mean(),med[F].mean()-med[G].mean(),stats.ttest_ind(med[F],med[G],equal_var=False).pvalue))
shifts=pd.Series({s:Xs.loc[s,F].mean()-Xs.loc[s,G].mean() for s in genes}); print('  per-gene shift (non-HK): median %.2f IQR [%.2f, %.2f]; fraction later in flight %.2f'%(shifts.median(),shifts.quantile(.25),shifts.quantile(.75),(shifts>0).mean()))
norms={'A_paper_Gusb+Actb':Xs.loc[['Gusb','Actb']].mean(axis=0),'B_all5HK':Xs.loc[HK].mean(axis=0),'C_median_all_genes':Xs.loc[genes].median(axis=0),'D_mean_all_genes':Xs.loc[genes].mean(axis=0)}
rows={}
for k,r in norms.items():
    d=Xs.sub(r,axis=1); lf={};pv={}
    for s in genes:
        g=d.loc[s,G].dropna(); f=d.loc[s,F].dropna()
        if len(g)>2 and len(f)>2: lf[s]=-(f.mean()-g.mean()); pv[s]=stats.ttest_ind(f,g,equal_var=False).pvalue
    rows[k]=pd.DataFrame({'l2fc':pd.Series(lf),'p':pd.Series(pv)})
S=[]
for k,r in rows.items():
    S.append((k,len(r),round(r.l2fc.median(),2),round((r.l2fc>0).mean(),2),int((r.l2fc.abs()>np.log2(1.5)).sum()),int((r.p<0.05).sum()),int(((r.p<0.05)&(r.l2fc>0)).sum()),int(((r.p<0.05)&(r.l2fc<0)).sum()),int(((r.p<0.05)&(r.l2fc.abs()>1)).sum())))
print(pd.DataFrame(S,columns=['normalisation','n','median_log2FC','frac_up','n_|FC|>1.5','n_p<.05','up','down','p<.05&|FC|>2']).to_string())
A=rows['A_paper_Gusb+Actb']; print('paper reports 30/84 with P<0.05 (sheet "P <" column):',sum(1 for g in pap if g in A.index and False))
# paper P column
t=open(E+'wong.txt').read(); i=[m.start() for m in re.finditer('Table 2\\. Gene array',t)][0]; seg=t[i:i+6000].split('Fold change P < Symbol Fold change P <')[1].split('Open in a new tab')[0].replace('\u2212','-').replace('- ','-')
pp={m.group(1):(float(m.group(2)),float(m.group(3).replace('<','').strip())) for m in re.finditer(r'([A-Z][A-Za-z0-9]+)(?: [ab])? (-?\d+\.?\d*) (<?\s?0\.\d+)',seg)}
print('paper Table 2: genes with P<=0.05: %d of %d ; up %d down %d'%(sum(v[1]<=0.05 for v in pp.values()),len(pp),sum(v[1]<=0.05 and v[0]>0 for v in pp.values()),sum(v[1]<=0.05 and v[0]<0 for v in pp.values())))
# genes significant in paper (A) vs significant under C
C=rows['C_median_all_genes']; sigp=[g for g,v in pp.items() if v[1]<=0.05]
print('of the %d genes significant in the paper: p<0.05 under global-median normalisation: %d ; |FC|>1.5 under C: %d ; sign unchanged: %d'%(len(sigp),int((C.p.reindex(sigp)<0.05).sum()),int((C.l2fc.reindex(sigp).abs()>np.log2(1.5)).sum()),int((np.sign(C.l2fc.reindex(sigp))==np.sign([pp[g][0] for g in sigp])).sum())))
# headline genes
top=['Ucp1','Acacb','Dio2','Slc2a4','Fasn','Cdkn1a','Srebf1','Gata3','Shh','Bmp2','Bmp7','Cfd','Nr1h3','Mapk14','Cebpb','Ccnd1','Ppargc1b','Ppard','Creb1','Tcf7l2']
T=pd.DataFrame({'paper':pd.Series({g:pp[g][0] for g in top}),'paper_P':pd.Series({g:pp[g][1] for g in top})})
for k,r in rows.items(): T[k]=[ (2**r.l2fc[g] if r.l2fc[g]>=0 else -2**(-r.l2fc[g])) for g in top]
T['p_under_C']=[C.p[g] for g in top]
print(T.round(3).to_string())
T.to_csv(BASE+'research_notes/NASA record verification/v8_crew_file_video_qpcr/checks/d3_headline_genes.csv')
