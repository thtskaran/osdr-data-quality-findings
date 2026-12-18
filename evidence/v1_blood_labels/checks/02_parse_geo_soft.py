import gzip, re, sys, csv
G='external/verification/v1_blood_labels/geo/'
out=[]
for gse in sys.argv[2].split(','):
    cur=None
    for line in gzip.open(G+gse+'_family.soft.gz','rt',errors='replace'):
        line=line.rstrip('\n')
        if line.startswith('^SAMPLE'):
            cur={'gse':gse,'gsm':line.split('=')[1].strip(),'chars':[]}; out.append(cur)
        elif cur is not None and line.startswith('!Sample_'):
            k,_,v=line.partition(' = ')
            k=k[8:]
            if k=='characteristics_ch1': cur['chars'].append(v)
            elif k in('title','source_name_ch1','description','platform_id','submission_date','last_update_date','supplementary_file','extract_protocol_ch1'): cur.setdefault(k,v)
        elif line.startswith('^PLATFORM') or line.startswith('^SERIES'): cur=None
w=csv.writer(open(sys.argv[1],'w'))
w.writerow(['gse','gsm','title','source','chars','description','platform','submit','update','suppl'])
for o in out:
    w.writerow([o['gse'],o['gsm'],o.get('title'),o.get('source_name_ch1'),'|'.join(o['chars']),o.get('description'),o.get('platform_id'),o.get('submission_date'),o.get('last_update_date'),o.get('supplementary_file')])
print(len(out))
