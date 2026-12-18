import sys,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
rows=[]
for n in [463,464,465,506,512,513,515,525,576,665,666,770]:
    fn,df=read(n,'s')[0]
    dc=[c for c in df.columns if 'Euthanasia Date' in c][0]
    for _,r in df.iterrows():
        m=re.search(r'_(FLT|GC|VIV)_([FGV]\d+)',r['Sample Name'])
        if not m: 
            print('no match',n,r['Sample Name']); continue
        rows.append((n,m.group(1),m.group(2),r[dc],r['Source Name']))
d=pd.DataFrame(rows,columns=['osd','grp','animal','date','source'])
t=d.groupby(['grp','animal'])['date'].apply(lambda s: dict(pd.Series(s).value_counts()))
piv=d.pivot_table(index=['grp','animal'],columns='osd',values='date',aggfunc=lambda s:'/'.join(sorted(set(s))))
print(piv.to_string())
# animals with >1 distinct date
multi=d.groupby(['grp','animal'])['date'].nunique()
print('animals with >1 distinct euthanasia date across studies:'); print(multi[multi>1])
for (g,a),k in multi[multi>1].items():
    sub=d[(d.grp==g)&(d.animal==a)]
    print(g,a,sub.groupby('date')['osd'].apply(lambda s: sorted(set(s))).to_dict())
