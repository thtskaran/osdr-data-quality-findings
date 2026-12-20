import pandas as pd, numpy as np, gzip, glob, io, itertools
from scipy import stats
OUT='how-it-was-tested/reprocessing-predictions/checks/'
def read_fe(p):
    t=gzip.open(p,'rt').read().split('\n'); i=[k for k,l in enumerate(t) if l.startswith('FEATURES')][0]
    df=pd.read_csv(io.StringIO('\n'.join(t[i:])),sep='\t',low_memory=False)
    df=df[df.ControlType==0]; return df.groupby('ProbeName').gProcessedSignal.mean()
own={}
for p in glob.glob('downloads/*.txt.gz'):
    g=p.split('/')[-1].split('_')[0]; own[g]=np.log2(read_fe(p).clip(lower=1))
N=pd.read_csv('data/OSD-455/GLDS-455_array_normalized_expression_GLmicroarray.csv',low_memory=False)
cols=[c for c in N.columns if c.startswith('GSM')]; N=N.drop_duplicates('ProbeName').set_index('ProbeName'); X=N[cols].astype(float)
rs=pd.read_csv('data/OSD-455/GLDS-455_array_microarray_v0_runsheet.csv').set_index('Sample Name')
day=rs['Factor Value[Time of Sample Collection after Treatment]']; dose=rs['Factor Value[Absorbed Radiation Dose]']
print('NASA columns',len(cols),'probes',len(X))
# P4a
for a,b in (('GSM3537692','GSM3537693'),('GSM3537707','GSM3537708')):
    print(f'NASA columns {a} vs {b}: max abs diff = {np.nanmax(np.abs(X[a]-X[b])):.6g}; identical = {X[a].equals(X[b])}')
j=lambda g: own[g].index.intersection(X.index)
for g in sorted(own):
    jj=j(g); print(g,'own file probes matched',len(jj))
for a,b in (('GSM3537692','GSM3537693'),('GSM3537707','GSM3537708')):
    jj=own[a].index.intersection(own[b].index); print(f'own files {a} vs {b}: Spearman %.4f Pearson %.4f ; max abs diff of log2 signal %.2f'%(stats.spearmanr(own[a][jj],own[b][jj])[0],stats.pearsonr(own[a][jj],own[b][jj])[0],np.abs(own[a][jj]-own[b][jj]).max()))
# own vs NASA columns: rank of NASA column for each own file
rows=[]
for g in sorted(own):
    jj=own[g].index.intersection(X.index); r=pd.Series({c:stats.spearmanr(own[g][jj],X.loc[jj,c])[0] for c in cols}).sort_values(ascending=False)
    print(g,'best NASA columns:',r.head(4).round(4).to_dict(),'; own-number column rho=%.4f'%r[g],'rank %d'%(list(r.index).index(g)+1))
    rows.append((g,r.index[0],r.iloc[0],r[g]))
pd.DataFrame(rows,columns=['own_file_gsm','best_nasa_column','rho_best','rho_own_number_column']).to_csv(OUT+'c1_osd455_own_vs_nasa.csv',index=False)
# P4b day score on undisputed
dis=['GSM3537693','GSM3537708','GSM3537692','GSM3537707']  # neighbours also excluded from training for safety
und=[c for c in cols if c not in dis]
lab={c:(2 if day[c]=='2 day' else 3 if day[c]=='3 day' else None) for c in und}
use=[c for c in und if lab[c] in (2,3)]
Xc=X.copy()
# remove dose-group means (within undisputed)
for dz in dose.unique():
    cs=[c for c in cols if dose[c]==dz]
    Xc[cs]=Xc[cs].sub(X[[c for c in cs if c in und]].mean(axis=1),axis=0)
def vec(tr):
    d2=[c for c in tr if lab[c]==2]; d3=[c for c in tr if lab[c]==3]; return Xc[d3].mean(axis=1)-Xc[d2].mean(axis=1)
def tsel(tr,k=500):
    d2=[c for c in tr if lab[c]==2]; d3=[c for c in tr if lab[c]==3]
    t=stats.ttest_ind(Xc[d3],Xc[d2],axis=1,equal_var=False).statistic; return pd.Series(np.nan_to_num(t),index=Xc.index).abs().sort_values(ascending=False).head(k).index
def dscore(v,gi,tr):
    d2=[c for c in tr if lab[c]==2]; d3=[c for c in tr if lab[c]==3]; w=(Xc.loc[gi,d3].mean(axis=1)-Xc.loc[gi,d2].mean(axis=1)); mid=(Xc.loc[gi,d3].mean(axis=1)+Xc.loc[gi,d2].mean(axis=1))/2
    return float(((v-mid)*w).sum()/np.sqrt((w**2).sum()))
err=0; sc_=[]
for c in use:
    tr=[x for x in use if x!=c]; gi=tsel(tr); s=dscore(Xc.loc[gi,c],gi,tr); sc_.append((c,lab[c],s)); err+= (s>0)!=(lab[c]==3)
print('day score LOO error on undisputed day-2/day-3 arrays (all doses): %d/%d'%(err,len(use)))
gi=tsel(use)
# place disputed: NASA column 708 (= data of 707, a day-2), own 708 file; own 693, NASA col 693
def own_vec(g):
    jj=own[g].index.intersection(X.index)
    # put the own file on the table's scale: quantile-map to the median NASA column distribution
    srt=np.sort(X.median(axis=1).dropna().values); v=own[g][jj]; rk=v.rank(method='first').values.astype(int)-1; q=pd.Series(srt[(rk*(len(srt)-1)//max(len(v)-1,1))],index=jj)
    return q
# dose-group centring for disputed: own-708 (10 Gy) and own-693 (3 Gy)
def centred(v,dz):
    cs=[c for c in und if dose[c]==dz]; return v-X[cs].mean(axis=1)
print('--- day scores (positive = day 3, negative = day 2); undisputed range: day2 mean %.2f, day3 mean %.2f'%(np.mean([s for c,l,s in sc_ if l==2]),np.mean([s for c,l,s in sc_ if l==3])))
for nm,v in (('NASA column GSM3537708 (data = GSM3537707 per the claim)',centred(X['GSM3537708'],'10 gray')),('NASA column GSM3537707',centred(X['GSM3537707'],'10 gray')),
             ('own GEO file GSM3537708 (file name says 3D)',None),('own GEO file GSM3537707 (2D)',None)):
    if v is None:
        g='GSM3537708' if '708' in nm else 'GSM3537707'; ov=own_vec(g); jj=ov.index.intersection(Xc.index); 
        # compare in rank space: centre with the same dose means after mapping to table scale
        v=centred(ov,'10 gray').reindex(Xc.index)
        # use only probes present
    vv=v.reindex(gi).dropna(); gg=vv.index; print(f'{nm}: day score {dscore(vv,gg,use) if False else float(((vv-((Xc.loc[gg,[c for c in use if lab[c]==3]].mean(axis=1)+Xc.loc[gg,[c for c in use if lab[c]==2]].mean(axis=1))/2))*(Xc.loc[gg,[c for c in use if lab[c]==3]].mean(axis=1)-Xc.loc[gg,[c for c in use if lab[c]==2]].mean(axis=1))).sum()/np.sqrt(((Xc.loc[gg,[c for c in use if lab[c]==3]].mean(axis=1)-Xc.loc[gg,[c for c in use if lab[c]==2]].mean(axis=1))**2).sum())):.2f}')
pd.DataFrame(sc_,columns=['gsm','day','score']).to_csv(OUT+'c1_osd455_day_scores.csv',index=False)
# own-file probe-level correlation against day-3 vs day-2 10 Gy undisputed arrays
for g in ('GSM3537708','GSM3537707'):
    jj=own[g].index.intersection(X.index); r={c:stats.spearmanr(own[g][jj],X.loc[jj,c])[0] for c in und if dose[c]=='10 gray'}
    r=pd.Series(r); print(g,'own file: mean rho with undisputed 10 Gy day2 arrays %.4f, day3 arrays %.4f'%(r[[c for c in r.index if day[c]=='2 day']].mean(),r[[c for c in r.index if day[c]=='3 day']].mean()))
