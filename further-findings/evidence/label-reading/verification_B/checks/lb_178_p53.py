# OSD-178: is GSM526647 (NASA: directly irradiated, 4 h; archive: bystander rep2) closer to direct-irradiated or bystander?
# Test stated before run: p53 target panel (CDKN1A, MDM2, GADD45A, BTG2, PLK2, BAX, TNFRSF10B, SESN1, DDB2, XPC, FDXR, TP53I3).
# Score = mean over panel of (log2 expr - mean log2 expr of same-time controls). Rule: sample is called "direct" if score is
# nearer the direct-irradiated 4 h mean than the bystander 4 h mean. Validated by leave-one-out on all other 4 h and 6 h samples.
# Second test: Pearson r over all genes of (sample - control mean) against the direct mean and the bystander mean.
import pandas as pd, numpy as np, csv
D='data/OSD-178/'
st=pd.read_csv(D+'GLDS-178_array_SampleTable_GLmicroarray.csv').set_index('sample')['group']
hdr=pd.read_csv(D+'GLDS-178_array_normalized_expression_GLmicroarray.csv',nrows=0).columns
samples=[c for c in hdr if c.startswith('GSM')]
df=pd.read_csv(D+'GLDS-178_array_normalized_expression_GLmicroarray.csv',usecols=['SYMBOL']+samples)
panel=['CDKN1A','MDM2','GADD45A','BTG2','PLK2','BAX','TNFRSF10B','SESN1','DDB2','XPC','FDXR','TP53I3']
df=df[df.SYMBOL.notna()].groupby('SYMBOL').mean(); panel=[g for g in panel if g in df.index]
print('panel genes present',[g for g in panel if g in df.index])
import re
def grp(s):
    g=st[s]
    kind='direct' if 'directly' in g else 'bystander' if 'bystander' in g else 'control'
    t=re.search(r'& ([\d.]+) hour',g).group(1)
    return kind,t
meta={s:grp(s) for s in samples}
out=[]
for t in ['0.5','1','2','4','6','24']:
    ctrl=[s for s in samples if meta[s]==('control',t)]
    if not ctrl: print('no control at',t); continue
    cm=df[ctrl].mean(axis=1)
    fc=df[samples].sub(cm,axis=0)
    score=fc.loc[panel].mean()
    d=[s for s in samples if meta[s]==('direct',t)]; b=[s for s in samples if meta[s]==('bystander',t)]
    print('time',t,'n ctrl',len(ctrl),'direct',len(d),'bystander',len(b),'mean score direct %.2f bystander %.2f control %.2f'%(score[d].mean(),score[b].mean(),score[ctrl].mean()))
    for s in d+b:
        # leave-one-out centroid
        dd=[x for x in d if x!=s]; bb=[x for x in b if x!=s]
        md,mb=score[dd].mean(),score[bb].mean()
        call='direct' if abs(score[s]-md)<abs(score[s]-mb) else 'bystander'
        pd_=np.corrcoef(fc[s],fc[dd].mean(axis=1))[0,1]; pb=np.corrcoef(fc[s],fc[bb].mean(axis=1))[0,1]
        out.append((t,s,meta[s][0],round(score[s],3),call,round(pd_,3),round(pb,3)))
r=pd.DataFrame(out,columns=['time','sample','nasa_group','panel_score','call_by_panel','r_to_direct_mean','r_to_bystander_mean'])
r['call_by_r']=np.where(r.r_to_direct_mean>r.r_to_bystander_mean,'direct','bystander')
print(r.to_string())
# accuracy excluding 647
x=r[r['sample']!='GSM526647']
for t in ['0.5','1','2','4','6','24']:
    y=x[x.time==t]; print('time',t,'panel acc',(y.call_by_panel==y.nasa_group).mean(),'r acc',(y.call_by_r==y.nasa_group).mean())
print('overall panel acc',(x.call_by_panel==x.nasa_group).mean(),'r acc',(x.call_by_r==x.nasa_group).mean(),'n',len(x))
r.to_csv('label-reading/verification_B/checks/lb_178_p53.csv',index=False)
