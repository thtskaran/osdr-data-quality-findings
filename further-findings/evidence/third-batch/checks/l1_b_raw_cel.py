# Raw-array check for OSD-3 / GSE23880. Uses GEO CEL files (gz) and NASA's own CEL files.
# 1 byte-compare NASA CEL vs GEO CEL per GSM.  2 map NASA processed columns to CELs (probe-level correlation).
# 3 gene-level flight-over-ground from RAW GEO CEL values labelled by GEO's own sample records.
import sys, gzip, json, hashlib, numpy as np, pandas as pd
sys.path.insert(0,'third-batch/checks')
from cellib import read_cel
from scipy import stats
T='downloads/'; OUT='third-batch/checks/'
gsm=list(range(588931,588949))
# GEO labels (from GEO sample records, characteristics: developmental stage; treatment group)
geo={}
for g in gsm:
    t=open(T+f'geo/GSM{g}.txt').read()
    st=[l.split(':',1)[1].strip() for l in t.splitlines() if l.startswith('!Sample_characteristics_ch1') and 'developmental stage' in l][0]
    tr=[l.split(':',1)[1].strip() for l in t.splitlines() if l.startswith('!Sample_characteristics_ch1') and 'environmental treatment' in l][0]
    geo[g]=('larva' if 'larva' in st else 'adult','control' if tr=='control' else 'flight')
print('GEO labels',geo)
# 1 compare bytes
import os
cmp=[]
for g in gsm:
    gz=gzip.open(T+f'geo_cel/GSM{g}.CEL.gz').read()
    p=T+f'nasa_cel/GSM{g}.CEL'
    n=open(p,'rb').read() if os.path.exists(p) else b''
    cmp.append((g,len(gz),len(n),hashlib.md5(gz).hexdigest(),hashlib.md5(n).hexdigest() if n else '',gz==n))
c=pd.DataFrame(cmp,columns=['gsm','geo_bytes','nasa_bytes','geo_md5','nasa_md5','identical']); print(c.to_string())
c.to_csv(OUT+'l1_b_cel_identity.csv',index=False)
# load raw intensities
cel={}
for g in gsm:
    cols,rows,m,h=read_cel(T+f'geo_cel/GSM{g}.CEL.gz'); cel[g]=m
print('cells',len(m),'cols',cols,'rows',rows)
pr=pd.read_csv('data/OSD-3/GLDS-3_array_normalized_intensities_probe_GLmicroarray.csv',usecols=lambda c: c in('ProbesetID','ProbeID','SYMBOL') or c.startswith('Dmel'),low_memory=False)
print('probe table',pr.shape)
sc=[c for c in pr.columns if c.startswith('Dmel')]
# 2 which index convention
idx=pr.ProbeID.values.astype(int)
best=None
for off in (-1,0):
    a=np.log2(cel[588931][idx+off]+1)
    r=stats.spearmanr(a,pr[sc[0]].values)[0]; print('offset',off,'spearman raw CEL 588931 vs NASA col FLT_larva_Rep1',round(r,4))
    if best is None or r>best[1]: best=(off,r)
off=best[0]; print('use offset',off)
M={g:np.log2(cel[g][idx+off]+1) for g in gsm}
# map each NASA column to best CEL
rows=[]
for s in sc:
    rs={g:stats.spearmanr(M[g],pr[s].values)[0] for g in gsm}
    top=sorted(rs.items(),key=lambda x:-x[1])[:2]
    rows.append((s,top[0][0],round(top[0][1],4),top[1][0],round(top[1][1],4),geo[top[0][0]][0],geo[top[0][0]][1]))
m=pd.DataFrame(rows,columns=['nasa_column','best_cel_gsm','rho','second_gsm','rho2','geo_stage_of_best_cel','geo_group_of_best_cel'])
print(m.to_string()); m.to_csv(OUT+'l1_b_column_to_cel.csv',index=False)
# 3 raw gene-level FL v GL (quantile-normalise log2 PM across 18 arrays over table probes)
X=np.vstack([M[g] for g in gsm]).T  # probes x arrays
rk=np.argsort(np.argsort(X,axis=0),axis=0); srt=np.sort(X,axis=0).mean(axis=1); Q=srt[rk]
P=pd.DataFrame(Q,columns=gsm); P['ps']=pr.ProbesetID.values
E=P.groupby('ps').mean()
E.to_csv(OUT+'l1_b_raw_probeset_log2_by_gsm.csv')
lar_f=[g for g in gsm if geo[g]==('larva','flight')]; lar_c=[g for g in gsm if geo[g]==('larva','control')]
ad_f=[g for g in gsm if geo[g]==('adult','flight')]; ad_c=[g for g in gsm if geo[g]==('adult','control')]
print('GEO larva flight',lar_f,'larva control',lar_c,'adult flight',ad_f,'adult control',ad_c)
d_l=E[lar_f].mean(axis=1)-E[lar_c].mean(axis=1); d_a=E[ad_f].mean(axis=1)-E[ad_c].mean(axis=1)
tt=stats.ttest_ind(E[lar_f],E[lar_c],axis=1); ta=stats.ttest_ind(E[ad_f],E[ad_c],axis=1)
R=pd.DataFrame({'larva_log2FC_flt_over_gc_GEOlabels':d_l,'larva_t_p':tt.pvalue,'adult_log2FC':d_a,'adult_t_p':ta.pvalue})
# compare with NASA-labelled grouping using the runsheet CEL assignment
rs=pd.read_csv('data/OSD-3/GLDS-3_array_microarray_v0_runsheet.csv')
rs['gsm']=rs['Array Data File Name'].str.extract(r'GSM(\d+)')[0].astype(int)
nl_f=rs[(rs['Factor Value[Developmental Stage]']=='third instar larva stage')&(rs['Factor Value[Spaceflight]']=='Space Flight')].gsm.tolist()
nl_c=rs[(rs['Factor Value[Developmental Stage]']=='third instar larva stage')&(rs['Factor Value[Spaceflight]']=='Ground Control')].gsm.tolist()
R['larva_log2FC_NASA_runsheet_grouping']=E[nl_f].mean(axis=1)-E[nl_c].mean(axis=1)
na_f=rs[(rs['Factor Value[Developmental Stage]']=='adult')&(rs['Factor Value[Spaceflight]']=='Space Flight')].gsm.tolist()
na_c=rs[(rs['Factor Value[Developmental Stage]']=='adult')&(rs['Factor Value[Spaceflight]']=='Ground Control')].gsm.tolist()
R['adult_log2FC_NASA_runsheet_grouping']=E[na_f].mean(axis=1)-E[na_c].mean(axis=1)
print('NASA runsheet larval flight CELs',nl_f,'larval ground CELs',nl_c,'adult flight',na_f,'adult ground',na_c)
R.to_csv(OUT+'l1_b_raw_gene_level.csv')
pv=json.load(open(OUT+'paper_table_values.json'))
rows=[]
for gname,p in pv['probes'].items():
    for ps in E.index[E.index.str.match(rf'^{p}_')]:
        rows.append((gname,ps,np.log2(pv['paper'][gname]),R.loc[ps,'larva_log2FC_flt_over_gc_GEOlabels'],R.loc[ps,'larva_t_p'],R.loc[ps,'larva_log2FC_NASA_runsheet_grouping'],R.loc[ps,'adult_log2FC'],R.loc[ps,'adult_t_p']))
t=pd.DataFrame(rows,columns=['gene','probeset','paper_log2FC','raw_larva_log2FC_GEO_labels','raw_larva_p','raw_larva_log2FC_runsheet_grouping','raw_adult_log2FC_GEO','raw_adult_p'])
t.to_csv(OUT+'l1_b_paper_genes_raw.csv',index=False)
pd.set_option('display.width',250); print(t.round(3).to_string())
print('paper vs raw(GEO labels): pearson',stats.pearsonr(t.paper_log2FC,t.raw_larva_log2FC_GEO_labels),'sign agree',(np.sign(t.paper_log2FC)==np.sign(t.raw_larva_log2FC_GEO_labels)).mean())
print('paper vs raw(NASA grouping): pearson',stats.pearsonr(t.paper_log2FC,t.raw_larva_log2FC_runsheet_grouping),'sign agree',(np.sign(t.paper_log2FC)==np.sign(t.raw_larva_log2FC_runsheet_grouping)).mean())
nasa=pd.read_csv(OUT+'l1_a_paper_vs_nasa.csv'); mm=t.merge(nasa[['probeset','nasa_log2fc_FLTvGC']],on='probeset')
print('raw(GEO labels) vs NASA FLTvGC: pearson',stats.pearsonr(mm.raw_larva_log2FC_GEO_labels,mm.nasa_log2fc_FLTvGC),'n',len(mm))
print('adult raw vs paper(no sig. adult genes) -- adult |log2FC| median on those genes',t.raw_adult_log2FC_GEO.abs().median())
# genome-wide strongest larval genes, per-sample values
top=R.sort_values('larva_t_p').head(12)
sy=pr.drop_duplicates('ProbesetID').set_index('ProbesetID').SYMBOL
print('\nstrongest larval genes (raw, GEO labels):')
for ps,r in top.iterrows(): print(ps,sy.get(ps),round(r.larva_log2FC_flt_over_gc_GEOlabels,2),'p=%.1e'%r.larva_t_p,'NASA-grouping FC',round(r.larva_log2FC_NASA_runsheet_grouping,2))
sel=[ps for ps in ['1627613_at','1641419_at','1637734_at','1635549_at','1632720_at','1625124_at'] if ps in E.index]
Sv=E.loc[sel,gsm].T.copy(); Sv['geo_stage']=[geo[g][0] for g in Sv.index]; Sv['geo_group']=[geo[g][1] for g in Sv.index]
Sv['nasa_sample_name_for_this_CEL']=[rs.set_index('gsm').loc[g,'Sample Name'].replace('Dmel_Hml-GAL4-UAS-GFP_wo_','') for g in Sv.index]
Sv.round(2).to_csv(OUT+'l1_b_strongest_genes_per_sample.csv'); print(Sv.round(2).to_string())
