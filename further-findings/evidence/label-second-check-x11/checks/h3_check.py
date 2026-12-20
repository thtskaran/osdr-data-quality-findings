import gzip,re,csv,os,sys
import pandas as pd
X='downloads/GSE20120_series_matrix.txt.gz'
geo={}
acc=title=None
for l in gzip.open(X,'rt'):
    if l.startswith('!Sample_geo_accession'): acc=[x.strip('"') for x in l.rstrip('\n').split('\t')[1:]]
    if l.startswith('!Sample_title'): title=[x.strip('"') for x in l.rstrip('\n').split('\t')[1:]]
    if l.startswith('!Sample_source_name_ch1'): src=[x.strip('"') for x in l.rstrip('\n').split('\t')[1:]]
geo=dict(zip(acc,zip(title,src)))
print('GEO samples',len(geo))
d='data/OSD-128/OSD-128_metadata_OSD-128-ISA/'
r=list(csv.reader(open(d+'s_OSD-128.txt'),delimiter='\t')); h=r[0]
ix=lambda n:h.index(n)
rows=[]
for row in r[1:]:
    gsm=row[ix('Sample Name')]; name=row[ix('Source Name')]
    dose=row[ix('Factor Value[Absorbed Radiation Dose]')]; mg=row[ix('Factor Value[Simulated Microgravity]')]
    ir=row[ix('Factor Value[Ionizing Radiation]')]; tm=row[ix('Factor Value[Time]')]
    gt,gs=geo[gsm]
    m=re.match(r'(\d+)[hg]-(1g|mmg)-',gt)
    gtime=m.group(1) if m else ''
    gmg='1G on Earth' if '1g' in gt else 'uG by RWV'
    gdose=re.search(r'\(([\d.]+) Gy\)',gs); gdose=gdose.group(1) if gdose else '0'
    gtime_src=re.search(r'for (\d+)h',gs); gtime_src=gtime_src.group(1) if gtime_src else ''
    flag=[]
    if gt!=name: flag.append('title!=NASAsource name (%s vs %s)'%(gt,name))
    if gtime_src!=tm: flag.append('time: NASA factor %r, GEO source_name %r, GEO title-time %r'%(tm,gtime_src,gtime))
    if gmg!=mg: flag.append('mg')
    if float(gdose)!=float(dose): flag.append('dose')
    if flag: print(gsm,name,flag)
    rows.append((gsm,name,gt,tm,gtime_src))
n=pd.read_csv('data/OSD-128/GLDS-128_microarray_GSE20120_sample_norm.csv',nrows=2)
print(list(n.columns)[:5],n.shape)
