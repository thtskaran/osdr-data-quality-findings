# Counts quoted in several claim sheets, from the side-by-side tables (label-reading/tables) and NASA ISA files.
import csv,glob,re,collections
T='label-reading/tables/'
def rows(s): return list(csv.DictReader(open(T+s+'.csv')))
def isa(s):
    f=glob.glob(f'data/{s}/*ISA/s_*.txt')[0]; r=list(csv.reader(open(f),delimiter='\t')); return r[0],r[1:]
print('== OSD-54 reference rows')
h,r=isa('OSD-54'); i=h.index('Characteristics[Material Type]'); j=h.index('Factor Value[Spaceflight]')
print(collections.Counter((x[i],x[j]) for x in r))
k=[n for n,x in enumerate(h) if x=='Parameter Value[ionizing radiation]'][0]
print('reference rows with space radiation:',sum(1 for x in r if x[i]=='reference RNA' and x[k]=='space radiation'))
print('== OSD-128 name token v Time factor')
r=rows('OSD-128'); bad=[]
for x in r:
    m=re.match(r'(\d+)h?g?-',x['source_name'].replace('4g-','4h-'))
    t=x['Factor Value[Time]']
    if m and t and (m.group(1)+' hour')!=t: bad.append((x['sample_name'],x['source_name'],t))
print('rows with token and Time:',sum(1 for x in r if re.match(r'\d+[hg]',x['source_name']) and x['Factor Value[Time]']),'mismatch:',bad)
print('== OSD-183 group v dose v distance v micronucleus')
c=collections.Counter()
for x in rows('OSD-183'):
    d=re.search(r'absorbed radiation dose: ([^;]*)',x['nasa_parameters'])
    c[(x['geo_source_name'].split(',')[1].strip(),x['Factor Value[Radiation Distance]'],x['Factor Value[Micronucleus Index]'],d.group(1))]+=1
for k,v in sorted(c.items()): print(v,k)
print('== OSD-354 stage v factor v archive')
c=collections.Counter((x['Characteristics[developmental stage]'],x['Factor Value[Age]'],x['geo_characteristics'].split('age group:')[-1].strip()) for x in rows('OSD-354'))
print(c)
print('== OSD-722 design cells')
c=collections.Counter((x['Characteristics[Symbiosis]'],x['Factor Value[Treatment]'],x['Factor Value[Time]']=='0 hour') for x in rows('OSD-722')); print(c)
print('== OSD-318 tags v factor')
c=collections.Counter((re.search(r'(CAPEg|GAMMA|CAPE|SHAM)',x['source_name']).group(1),x['Factor Value[Ionizing Radiation]']) for x in rows('OSD-318')); print(c)
print('== OSD-11 channel-2 rows')
r=rows('OSD-11'); c2=[x for x in r if x['sample_name'].endswith(' 2')]
print(len(c2),collections.Counter(x['Factor Value[Spaceflight]'] for x in c2), 'gDNA text in source:',sum('gDNA' in x['geo_source_name'] for x in c2))
print('GSM341670-75 channel 1 rows with Growth medium LB:',sum(1 for x in r if x['sample_name'].endswith(' 1') and x['sample_name'][:9] in ('GSM341670','GSM341671','GSM341672','GSM341673','GSM341674','GSM341675') and 'Lennox' in x['nasa_parameters']))
