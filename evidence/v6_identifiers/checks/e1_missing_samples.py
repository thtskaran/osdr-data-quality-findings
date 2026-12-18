import pandas as pd, glob, os, re, sys
import csv
def cols(f):
    with open(f,newline='',encoding='utf-8',errors='replace') as fh:
        return next(csv.reader(fh))
studies=[207,235,244,246,323,506,515,611,936,423,462,514]
for n in studies:
    print('\n######## OSD-%d'%n)
    fl=sorted(os.listdir(f'data/OSD-{n}'))
    rs=[f for f in fl if 'runsheet' in f.lower() and f.endswith('.csv')]
    for r in rs:
        d=pd.read_csv(f'data/OSD-{n}/{r}')
        names=list(d['Sample Name']); 
        print('runsheet',r,len(names),'samples; has_ERCC/paired:',d.get('paired_end',pd.Series()).unique()[:2])
        # matching processed files
        sfx=''
        for kind in ['Normalized_Counts','RSEM_Unnormalized_Counts','STAR_Unnormalized_Counts','VST_Counts','SampleTable']:
            for f in fl:
                if kind in f and f.endswith('.csv') and 'rRNArm' not in f:
                    # restrict to same RNA type tag (mRNA/totRNA/UPX) if present
                    tag=re.search(r'(mRNA|totRNA|UPX)',r); 
                    if tag and not re.search(tag.group(1),f): continue
                    c=cols(f'data/OSD-{n}/'+f)
                    if c is None: continue
                    if kind=='SampleTable': c=[r_[0] for r_ in list(csv.reader(open(f'data/OSD-{n}/'+f)))[1:]]
                    else: c=c[1:]
                    miss=[x for x in names if x not in c]; extra=[x for x in c if x not in names]
                    print(f'  {f}: {len(c)} cols; runsheet samples missing: {miss}; extra: {extra}')
    for f in fl:
        if 'qc_metrics' in f or f.endswith('.md') and 'software' not in f.lower():
            print('  file of interest:',f)
