# OSD-178 second test (stated before run): data-driven direct-irradiation signature.
# Signature = 150 genes with largest t (direct vs control+bystander) pooled over 2, 4, 6 h, computed WITHOUT the sample being scored.
# Score = mean of the signature genes' log2 expression minus same-time control mean. Sample called "direct" if score is above the
# midpoint of the direct and non-direct means of the other 4 h samples. Leave-one-out on every 2/4/6 h sample (validation), then GSM526647.
import pandas as pd, numpy as np, re, warnings
warnings.filterwarnings('ignore')
D='data/OSD-178/'
st=pd.read_csv(D+'GLDS-178_array_SampleTable_GLmicroarray.csv').set_index('sample')['group']
hdr=pd.read_csv(D+'GLDS-178_array_normalized_expression_GLmicroarray.csv',nrows=0).columns
S=[c for c in hdr if c.startswith('GSM')]
df=pd.read_csv(D+'GLDS-178_array_normalized_expression_GLmicroarray.csv',usecols=['SYMBOL']+S)
df=df[df.SYMBOL.notna()].groupby('SYMBOL').mean()
def meta(s):
    g=st[s]; k='direct' if 'directly' in g else 'bystander' if 'bystander' in g else 'control'
    return k,re.search(r'& ([\d.]+) hour',g).group(1)
M={s:meta(s) for s in S}
fc=pd.DataFrame(index=df.index)
for t in ['0.5','1','2','4','6','24']:
    c=[s for s in S if M[s]==('control',t)]; cm=df[c].mean(axis=1)
    for s in S:
        if M[s][1]==t: fc[s]=df[s]-cm
use=[s for s in S if M[s][1] in ('2','4','6')]
from scipy import stats
def sig(excl):
    a=[s for s in use if M[s][0]=='direct' and s not in excl]; b=[s for s in use if M[s][0]!='direct' and s not in excl]
    t,_=stats.ttest_ind(fc[a].values,fc[b].values,axis=1,equal_var=False)
    t=pd.Series(t,index=fc.index).dropna()
    return t.sort_values(ascending=False).index[:150]
rows=[]
for s in use:
    ex=[s,'GSM526647']
    g=sig(ex)
    sc=fc.loc[g].mean()
    t=M[s][1]
    oth=[x for x in S if M[x][1]==t and x not in ex]
    md=np.mean([sc[x] for x in oth if M[x][0]=='direct']); mn=np.mean([sc[x] for x in oth if M[x][0]!='direct'])
    call='direct' if sc[s]>(md+mn)/2 else 'not direct'
    rows.append((s,M[s][0],t,round(sc[s],3),round(md,3),round(mn,3),call))
r=pd.DataFrame(rows,columns=['sample','nasa_group','time','score','mean_direct_others','mean_notdirect_others','call'])
print(r.to_string())
x=r[r['sample']!='GSM526647']; x['ok']=((x.call=='direct')==(x.nasa_group=='direct'))
print('LOO accuracy 2/4/6 h:',x.ok.mean(),'n',len(x)); print(x.groupby('time').ok.mean())
# score of 647 also vs full set of 4 h scores with signature from all other samples (done above); also report 647 compared to its group
