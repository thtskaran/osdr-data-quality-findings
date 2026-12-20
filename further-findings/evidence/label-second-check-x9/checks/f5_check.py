import csv,re,collections
import numpy as np, pandas as pd
R=''; X=R+'downloads/'
OUT=R+'label-second-check-x9/checks/'
# 1 archive labels
geo={};cur=None
for line in open(X+'f5_gsms.txt'):
    line=line.rstrip('\n')
    if line.startswith('^SAMPLE'): cur=line.split(' = ')[1]; geo[cur]={}
    elif line.startswith('!Sample_title'): geo[cur]['title']=line.split(' = ',1)[1]
    elif 'treatment:' in line: geo[cur]['treat']=line.split('treatment: ')[1]
    elif 'time:' in line and 'Sample_char' in line: geo[cur]['time']=line.split('time: ')[1]
s=list(csv.reader(open(R+'data/OSD-178/OSD-178_metadata_E-GEOD-21059-ISA/s_OSD-178.txt'),delimiter='\t')); h=s[0]
m={'bystander (inner dish)':'bystander','directly irradiated (outer dish)':'irradiated','Not Applicable':'control'}
rows=[]
for r in s[1:]:
    d=dict(zip(h,r)); g=d['Sample Name']
    nasa=m[d['Factor Value[Radiation Distance]']]; 
    nt=d['Factor Value[Time of Sample Collection After Treatment]'] if 'Factor Value[Time of Sample Collection After Treatment]' in d else [v for k,v in d.items() if 'Time' in k and 'Factor' in k][0]
    rows.append((g,nasa,nt,geo[g]['treat'],geo[g]['time'],geo[g]['title']))
bad=[x for x in rows if x[1]!=x[3] or float(x[2])!=float(re.sub(r'[^0-9.]','',x[4]))]
print('samples',len(rows),'NASA vs GEO treatment/time mismatches',len(bad)); 
for b in bad: print('  MISMATCH',b)
print('GEO group sizes by time/treat',sorted(collections.Counter((x[3],x[4]) for x in rows).items()))
print('NASA group sizes',sorted(collections.Counter((x[1],x[2]) for x in rows).items()))
# 2 label-free p53 test
hdr=pd.read_csv(R+'data/OSD-178/GLDS-178_array_normalized_expression_GLmicroarray.csv',nrows=0).columns
gs=[c for c in hdr if c.startswith('GSM')]
df=pd.read_csv(R+'data/OSD-178/GLDS-178_array_normalized_expression_GLmicroarray.csv',usecols=['SYMBOL']+gs)
print('probes',len(df))
ex=df.groupby('SYMBOL').mean()
print('gene symbols',ex.shape, 'range',float(ex.values.min()),float(ex.values.max()))
p53=['CDKN1A','MDM2','FDXR','GADD45A','BAX','PHLDA3','TNFRSF10B','SESN1','ZMAT3','XPC','DDB2','BTG2','POLH','RRM2B','TP53I3','PCNA']
p53=[g for g in p53 if g in ex.index]; print('p53 genes present',p53)
lab={x[0]:x for x in rows}
res=[]
for t in sorted({x[2] for x in rows},key=float):
    ids=[x[0] for x in rows if x[2]==t and x[0] in ex.columns]
    ctrl=[i for i in ids if lab[i][3]=='control']
    base=ex.loc[p53,ctrl].mean(axis=1)
    for i in ids:
        sc=float((ex.loc[p53,i]-base).mean())
        res.append(dict(gsm=i,time=t,nasa=lab[i][1],geo=lab[i][3],p53score=sc))
rd=pd.DataFrame(res); rd.to_csv(OUT+'F5_p53_scores.csv',index=False)
pd.set_option('display.width',200)
print(rd.pivot_table(index='time',columns='nasa',values='p53score',aggfunc=['mean','min','max']).round(3).reindex(sorted(rd.time.unique(),key=float)))
t4=rd[rd.time=='4']; print(t4.sort_values('p53score').to_string())
# classifier validity: threshold midway between mean(directly irradiated) and mean(others) per time using GEO labels, leave-one-out
errs=0;n=0;det=[]
for t,g in rd.groupby('time'):
    for i,r in g.iterrows():
        o=g.drop(i); mi=o[o.geo=='irradiated'].p53score.mean(); mo=o[o.geo!='irradiated'].p53score.mean(); thr=(mi+mo)/2
        pred='irradiated' if r.p53score>thr else 'other'; true='irradiated' if r.geo=='irradiated' else 'other'
        n+=1; errs+= pred!=true; det.append((t,r.gsm,r.geo,round(r.p53score,2),pred))
print('LOO p53-score classifier (direct vs not) errors',errs,'of',n)
print([d for d in det if (d[4]=='irradiated')!=(d[2]=='irradiated')])
# GSM526647 specifically
r=rd[rd.gsm=='GSM526647'].iloc[0]; g=rd[(rd.time=='4')&(rd.gsm!='GSM526647')]
print('GSM526647 score',r.p53score,'direct 4h',g[g.geo=='irradiated'].p53score.round(3).tolist(),'bystander 4h',g[g.geo=='bystander'].p53score.round(3).tolist(),'control 4h',g[g.geo=='control'].p53score.round(3).tolist())
# per-gene
base=ex.loc[p53,[x[0] for x in rows if x[2]=='4' and x[3]=='control']].mean(axis=1)
print((ex.loc[p53,['GSM526642','GSM526643','GSM526644','GSM526645','GSM526647','GSM526646','GSM526648','GSM526649']].sub(base,axis=0)).round(2).to_string())
