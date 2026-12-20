# Totals across batches two to four, from the three consolidated.csv files (CONFIRMED rows; primary studies named before any parenthesis).
import csv,re,collections
R=''
def prim(s):
    s=re.sub(r'\([^)]*\)','',s); return set(re.findall(r'OSD-\d+',s))
rows=[]
for b,k in [('second_batch','FINAL_verdict'),('third_batch','final_verdict'),('fourth_batch','final_verdict')]:
    for x in csv.DictReader(open(R+b+'/consolidated.csv')):
        rows.append((b,x['id'],x[k],x['tier'].split(' ')[0],prim(x['studies'])))
c=collections.Counter((b,v,t) for b,i,v,t,s in rows if v in('CONFIRMED','CONFIRMED IN PART'))
for b in ('second_batch','third_batch','fourth_batch'):
    print(b,{(v,t):n for (bb,v,t),n in sorted(c.items()) if bb==b})
for v in ('CONFIRMED','CONFIRMED IN PART'):
    print(v,'all batches by tier',{t:sum(n for (b,vv,tt),n in c.items() if vv==v and tt==t) for t in ('1','2','3')})
dup={'A01'}   # same finding as T01
conf=[r for r in rows if r[2]=='CONFIRMED' and r[1] not in dup]
print('CONFIRMED distinct findings by tier',collections.Counter(r[3] for r in conf))
for t in ('1','2','3'):
    print('tier',t,'studies',len(set().union(*[r[4] for r in conf if r[3]==t])))
t1=set().union(*[r[4] for r in conf if r[3]=='1']); t12=set().union(*[r[4] for r in conf if r[3] in('1','2')]); allc=set().union(*[r[4] for r in conf])
print('studies tier1',len(t1),sorted(t1,key=lambda s:int(s[4:])))
print('studies tier1 or 2',len(t12)); print('studies any confirmed',len(allc))
# not-confirmed etc
print(collections.Counter((b,v) for b,i,v,t,s in rows if v not in('CONFIRMED','CONFIRMED IN PART')))
