# OSD-432: GSM1848867 -- archive title says rapamycin (NASA follows), archive source name and protocol field say placebo.
# Independent test (stated before the run): treatment signature learned WITHOUT the sample. Within the Fbxw7+/+ and Fbxw7+/- genotypes
# separately, genes' rapamycin-minus-placebo mean difference (all other 39 arrays, using the title/NASA label) is computed; the top 200 |t| genes
# (t from a Welch test with genotype as stratum: mean of the two genotype-specific t) form a score; the sample is classified by which side
# of the midpoint of the two group means its score falls. Validation: leave-one-out on the other 39 arrays (accuracy reported).
import pandas as pd,numpy as np,gzip,re
from scipy import stats
R=''
f=R+'downloads/GSE71975_series_matrix.txt.gz'
meta={};rows=[]
with gzip.open(f,'rt') as fh:
    inmat=False
    for line in fh:
        if line.startswith('!Sample_geo_accession'): gsm=line.rstrip('\n').split('\t')[1:]; gsm=[x.strip('"') for x in gsm]
        if line.startswith('!series_matrix_table_begin'): inmat=True; continue
        if line.startswith('!series_matrix_table_end'): break
        if inmat: rows.append(line.rstrip('\n').split('\t'))
hdr=[x.strip('"') for x in rows[0]]; M=pd.DataFrame(rows[1:],columns=hdr).set_index('ID_REF').astype(float)
print('matrix',M.shape)
import csv
lab={r['sample_name']:r for r in csv.DictReader(open(R+'label-reading/tables/OSD-432.csv'))}
trt={s:lab[s]['Factor Value[Treatment]'] for s in M.columns}; gen={s:lab[s]['Factor Value[Genotype]'] for s in M.columns}
M=M.loc[M.notna().all(axis=1)]
def tstat(cols):
    a=[s for s in cols if trt[s]=='rapamycin']; b=[s for s in cols if trt[s]=='placebo']
    t,_=stats.ttest_ind(M[a].values,M[b].values,axis=1,equal_var=False); return pd.Series(t,index=M.index)
def signature(excl):
    cols=[s for s in M.columns if s not in excl]
    ts=[tstat([s for s in cols if gen[s]==g]) for g in set(gen.values())]
    tt=sum(ts)/len(ts); tt=tt.dropna()
    top=tt.abs().sort_values(ascending=False).index[:200]; return top,np.sign(tt[top])
def score(top,sg,s): 
    return (M.loc[top,s].sub(M.loc[top].mean(axis=1))*sg).mean()
res=[]
for s in M.columns:
    top,sg=signature([s,'GSM1848867'])
    sc={x:score(top,sg,x) for x in M.columns if x!='GSM1848867'}|{s:score(top,sg,s)}
    others=[x for x in M.columns if x not in (s,'GSM1848867')]
    ma=np.mean([sc[x] for x in others if trt[x]=='rapamycin']); mb=np.mean([sc[x] for x in others if trt[x]=='placebo'])
    call='rapamycin' if abs(sc[s]-ma)<abs(sc[s]-mb) else 'placebo'
    res.append((s,trt[s],round(sc[s],3),call,call==trt[s]))
r=pd.DataFrame(res,columns=['sample','label','score','call','ok'])
x=r[r['sample']!='GSM1848867']
print('LOO accuracy on 39 other arrays:',x.ok.sum(),'of',len(x))
print(r[r['sample']=='GSM1848867'])
top,sg=signature(['GSM1848867'])
sc=pd.Series({x:score(top,sg,x) for x in M.columns})
ma=sc[[s for s in M.columns if s!='GSM1848867' and trt[s]=='rapamycin']]; mb=sc[[s for s in M.columns if trt[s]=='placebo' and s!='GSM1848867']]
print('score GSM1848867 %.3f | rapamycin-labelled mean %.3f (sd %.3f, n %d) | placebo-labelled mean %.3f (sd %.3f, n %d)'%(sc['GSM1848867'],ma.mean(),ma.std(),len(ma),mb.mean(),mb.std(),len(mb)))
print('z vs rapamycin %.2f ; z vs placebo %.2f'%((sc['GSM1848867']-ma.mean())/ma.std(),(sc['GSM1848867']-mb.mean())/mb.std()))
print('nearest centroid call:', 'rapamycin' if abs(sc['GSM1848867']-ma.mean())<abs(sc['GSM1848867']-mb.mean()) else 'placebo')
r.to_csv(R+'label-reading/verification_B/checks/lb_432_loo.csv',index=False)
