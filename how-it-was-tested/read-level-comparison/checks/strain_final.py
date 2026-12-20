import csv, re, collections
D='how-it-was-tested/read-level-comparison/'
NRV=''
cl={r['nasa_srr']:r for r in csv.DictReader(open(NRV+'fourth-batch-x8/checks/e7_rows.csv'))}
norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
out=[]; c=collections.Counter()
for r in csv.DictReader(open(D+'checks/species_391.csv')):
    m=re.search(r' strain (.+?) NODE_',r['best_header']); bs=m.group(1) if m else ''
    e=cl[r['run']]; arch=e['archive_isolate_of_that_srr']; nasa=e['isolate']
    margin=float(r['best_score'])-float(r['second_score'])
    disputed = norm(arch)!=norm(nasa)
    res = 'tie (margin<0.02)' if margin<0.02 else ('reads match archive isolate' if norm(bs)==norm(arch) else ('reads match NASA name' if norm(bs)==norm(nasa) else 'reads match other isolate'))
    c[('disputed' if disputed else 'control', res)]+=1
    out.append(dict(nasa_strain=nasa, run=r['run'], archive_isolate_of_run=arch, best_assembly_strain=bs, best=r['best_score'], second=r['second_score'], margin=round(margin,4), disputed=disputed, result=res))
for k,v in sorted(c.items()): print(k,v)
with open(D+'strain_rows_391.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,list(out[0].keys())); w.writeheader(); w.writerows(out)
