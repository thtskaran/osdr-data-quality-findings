import pandas as pd, numpy as np, re, gzip, io
from scipy import stats
R=''
paper=open(R+'downloads/paper.txt').read()
def tab(tn,nxt):
    i=paper.find('journal.pone.0057860.'+tn); j=paper.find(nxt,i) if nxt else i+6000
    s=paper[i:j]; return re.findall(r'(\d{7}_(?:s_|x_)?at)\s+([\d.]+)\s',s)
up=tab('t002','journal.pone.0057860.t003'); dn=tab('t003','Assignment') 
print(len(up),len(dn))
pp={}
for p,f in up: pp[p]=float(f)
for p,f in dn: pp[p]=-float(f)   # signed uG/control as printed
print(len(pp))
de=pd.read_csv(R+'data/OSD-43/GLDS-43_array_differential_expression_GLmicroarray.csv',low_memory=False).set_index('ProbesetID')
cols=[c for c in de.columns if c.startswith('Ecol_')]
C=cols[:4];T=cols[4:]
# (a) which way does the table log ratio run
a=de['Log2fc_(1G on Earth)v(uG with clinorotation)']; b=de['Log2fc_(uG with clinorotation)v(1G on Earth)']
gm1=de['Group.Mean_(1G on Earth)']; gm2=de['Group.Mean_(uG with clinorotation)']
print('(a) corr(col1 , gm1-gm2)=',np.corrcoef(a,gm1-gm2)[0,1],' max abs diff',np.abs(a-(gm1-gm2)).max(),' col2 vs gm2-gm1 maxdiff',np.abs(b-(gm2-gm1)).max())
print('computed from sample cols: maxdiff',np.abs((de[T].mean(1)-de[C].mean(1))-b).max())
print('n sig adj<0.05 (both)',(de['Adj.p.value_(uG with clinorotation)v(1G on Earth)']<0.05).sum(),' min adj',de['Adj.p.value_(uG with clinorotation)v(1G on Earth)'].min(),' n raw p<0.05',(de['P.value_(uG with clinorotation)v(1G on Earth)']<0.05).sum(), 'rows',len(de))
# GEO matrix
lines=gzip.open(R+'downloads/sm.gz','rt').read().split('!series_matrix_table_begin')[1].split('!series_matrix_table_end')[0].strip()
g=pd.read_csv(io.StringIO(lines),sep='\t',index_col=0)
g.columns=[c.strip('"') for c in g.columns]; g.index=[i.strip('"') for i in g.index]
print('GEO shape',g.shape,' NASA shape',de.shape,' common probesets',len(set(g.index)&set(de.index)))
com=sorted(set(g.index)&set(de.index)); 
# (d) sample-vs-sample correlation, NASA log2 vs log2 GEO MAS5
lg=np.log2(g.loc[com].clip(lower=1e-3))
M=pd.DataFrame({c:[stats.spearmanr(de.loc[com,c],lg[s])[0] for s in g.columns] for c in cols},index=g.columns)
print('(d) Spearman NASA col (columns) x GEO GSM (rows)');print(M.round(3).to_string())
print('best GEO per NASA col:',M.idxmax().to_dict())
# (a/b/e) paper vs NASA vs GEO on the 100 probes
rows=[]
gC=g[['GSM998832','GSM998833','GSM998834','GSM998835']];gT=g[['GSM998836','GSM998837','GSM998838','GSM998839']]
for p,f in pp.items():
    if p not in de.index: rows.append((p,f,np.nan,np.nan,np.nan,np.nan,np.nan));continue
    n=b.loc[p]; 
    geo=np.log2(max(gT.loc[p].mean(),1e-3)/max(gC.loc[p].mean(),1e-3)) if p in g.index else np.nan
    gm=np.log2(np.median(gT.loc[p].clip(lower=1e-3)) /np.median(gC.loc[p].clip(lower=1e-3))) if p in g.index else np.nan
    rows.append((p,f,np.log2(abs(f))*np.sign(f),n,de.loc[p,'P.value_(uG with clinorotation)v(1G on Earth)'],geo,gm))
d=pd.DataFrame(rows,columns=['probe','paper_fc_signed','paper_log2_signed','nasa_log2_uG_over_1G','nasa_rawp','geo_mas5_log2_mean_ratio','geo_median_ratio'])
d['nasa_sign_agrees']=np.sign(d.nasa_log2_uG_over_1G)==np.sign(d.paper_log2_signed)
d['geo_sign_agrees']=np.sign(d.geo_mas5_log2_mean_ratio)==np.sign(d.paper_log2_signed)
d.to_csv(R+'how-it-was-tested/lead-not-confirmed-OSD-43/checks/paper_probes_vs_nasa_geo.csv',index=False)
print(len(d),'probes; found in NASA',d.nasa_log2_uG_over_1G.notna().sum())
print('NASA agree sign:',d.nasa_sign_agrees.sum(),' GEO MAS5 agree:',d.geo_sign_agrees.sum())
print('corr paper vs nasa log2',stats.spearmanr(d.paper_log2_signed,d.nasa_log2_uG_over_1G,nan_policy='omit'))
print('corr paper vs geo',stats.spearmanr(d.paper_log2_signed,d.geo_mas5_log2_mean_ratio,nan_policy='omit'))
print('corr nasa vs geo (100)',stats.spearmanr(d.nasa_log2_uG_over_1G,d.geo_mas5_log2_mean_ratio,nan_policy='omit'))
print(d.assign(nasa_abs=d.nasa_log2_uG_over_1G.abs()).nasa_abs.describe())
# all-probes: NASA vs GEO ratio
allr=pd.DataFrame({'n':b.loc[com],'g':np.log2(gT.loc[com].mean(1)/gC.loc[com].mean(1)).replace([np.inf,-np.inf],np.nan)})
print('all probes corr nasa log2fc vs GEO MAS5 log ratio',allr.corr(method='spearman').iloc[0,1])
