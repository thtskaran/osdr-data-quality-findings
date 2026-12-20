import csv, collections
D='how-it-was-tested/read-level-comparison/'
rv=list(csv.DictReader(open(D+'rna_verdicts.csv')))
for st in ('720','825','871'):
  for kind in ('True','False'):
    for ft in ('A','B'):
        s=[x for x in rv if x['study']==st and x['disputed']==kind and x['filetype'][0]==ft and x['mate']=='1']
        if not s: continue
        cl=[max(float(x['share_claimed_inorder']),float(x['claimed_exact'])) for x in s]; ow=[max(float(x['share_own_inorder']),float(x['own_exact'])) for x in s]
        cs=[float(x['claimed_set32']) for x in s]; os_=[float(x['own_set32']) for x in s]
        print(st,'disputed' if kind=='True' else 'control',ft,len(s),'claimed inorder min %.3f own inorder max %.3f claimed set32 min %.3f own set32 max %.3f'%(min(cl),max(ow),min(cs),max(os_)))
rows=list(csv.DictReader(open(D+'rows_all_srr.csv')))
for st in ('86','340','350','391'):
    s=[x for x in rows if x['study']==st and x['reads_compared']]
    a=[float(x['share_claimed']) for x in s]; o=[float(x['share_own']) for x in s if x['share_own']!='' and x['disputed_by_claim']=='True']; t=[float(x['share_third']) for x in s if x['share_third']!='']
    print(st,len(s),'attached min',min(a),'own max (disputed)',max(o) if o else None,'third max',max(t) if t else None,'min n',min(int(x['reads_compared']) for x in s))
