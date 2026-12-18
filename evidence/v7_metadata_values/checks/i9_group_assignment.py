"""V7-I extra: is NASA's SampleTable sample->group assignment the same as the group implied by the run sheet's Factor Value columns (joined ' & ', mangled by make.names for RNA-seq)?
Per study, per run sheet vs each SampleTable in the folder; counts samples whose group differs."""
import csv,glob,os,re,collections
R='<project>/data/'
O='<project>/research_notes/NASA record verification/v7_metadata_values/'
mk=lambda s: re.sub(r'[^\w.]','.',s)
rows=[]
for rs in sorted(glob.glob(R+'OSD-*/*runsheet*.csv')):
    d=os.path.dirname(rs); osd=d.split('/')[-1]
    t=list(csv.reader(open(rs,newline='',encoding='utf-8',errors='replace')))
    h=t[0]; fi=[i for i,x in enumerate(h) if x.startswith('Factor Value')]
    if not fi: continue
    sn=h.index('Sample Name')
    exp={row[sn]:' & '.join(row[i] for i in fi) for row in t[1:] if len(row)>max(fi)}
    for sf in sorted(glob.glob(d+'/*SampleTable*.csv')):
        s=list(csv.reader(open(sf,newline='',encoding='utf-8',errors='replace')))
        got={r[0]:r[1] for r in s[1:] if len(r)>1}
        common=[k for k in got if k in exp]
        if not common: continue
        def norm(g): return g
        bad=[k for k in common if got[k] not in (mk(exp[k]),exp[k],'('+exp[k]+')')]
        rows.append((osd,os.path.basename(rs),os.path.basename(sf),len(common),len(bad),';'.join(f'{k}:{got[k]}!={exp[k]}' for k in bad[:3])))
c=collections.Counter(r[4]>0 for r in rows)
print('pairs (runsheet,SampleTable) compared:',len(rows),'with >=1 sample group differing:',c[True])
for r in rows:
    if r[4]: print(*r,sep=' | ')
