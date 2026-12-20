# OSD-51: for every two-channel sample (name 'GSMxxxx 1' sample channel, 'GSMxxxx 2' reference channel) compare NASA's Tissue factor of channel 1
# with the tissue named in the NASA Tissue factor of channel 2 (cRNA pool).
import csv,re,collections
rows=list(csv.DictReader(open('label-reading/tables/OSD-51.csv')))
by=collections.defaultdict(dict)
for r in rows:
    m=re.match(r'(GSM\d+) ([12])$',r['sample_name'])
    if m: by[m.group(1)][m.group(2)]=r['Factor Value[Tissue]']
n=0;bad=[]
for g,d in by.items():
    if '1' in d and '2' in d:
        n+=1
        t1='Soleus' if 'oleus' in d['1'] else 'Vastus Lateralis'
        t2='Soleus' if 'oleus' in d['2'] else 'Vastus Lateralis' if 'astus' in d['2'] else '?'
        if t1!=t2: bad.append((g,d['1'],d['2']))
print('two-channel samples',n,'; channel-2 pool tissue differs from channel-1 tissue in',len(bad)); print(bad)
