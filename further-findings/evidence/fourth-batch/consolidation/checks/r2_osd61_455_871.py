# Reconciliation items: OSD-61 (rows wrong on flight/ground and on genotype), OSD-455 (group of the two duplicated columns),
# OSD-871 (rows crossing the microglia factor). Inputs: NASA run sheets and tables (local copy), read only.
import csv,re
R=''
print('== OSD-61')
rows=list(csv.DictReader(open(R+'data/OSD-61/GLDS-61_array_microarray_v0_runsheet.csv')))
fg=set();gt=set()
for r in rows:
    src=r['Source Name']             # depositor's name, from s_OSD-61.txt: e.g. 'Flight Tg2'
    cel=re.search(r'GLDS-61_microarray_(.+)\.CEL',r['Array Data File Name']).group(1)   # attached file, e.g. Ground_t1_tail
    s_cond='Flight' if src.startswith('Flight') else 'Ground'
    s_gen='WT' if 'WT' in src else 'Tg'
    f_cond='Flight' if cel.startswith('Flight') else 'Ground'
    f_gen='WT' if cel.endswith('t3_tail') else 'Tg'          # depositor: t1,t2 transgenic; t3 wild type (E-MTAB-2871 SDRF)
    correct=src.replace('Flight Tg','Flight_t').replace('Ground Tg','Ground_t').replace('Flight WT3','Flight_t3').replace('Ground WT3','Ground_t3')+'_tail'
    print(r['Sample Name'].replace('Mmus_C57-10J_SKN_',''),'|',src,'| attached',cel,'| should be',correct,'| flight/ground wrong' if s_cond!=f_cond else '| flight/ground right','| genotype wrong' if s_gen!=f_gen else '| genotype right')
    if s_cond!=f_cond: fg.add(r['Sample Name'])
    if s_gen!=f_gen: gt.add(r['Sample Name'])
    assert (cel!=correct)
print('flight/ground wrong',len(fg),'genotype wrong',len(gt),'both',len(fg&gt),'any',len(fg|gt),'of',len(rows))
print('\n== OSD-455')
grp={r['sample']:r['group'] for r in csv.DictReader(open(R+'data/OSD-455/GLDS-455_array_SampleTable_GLmicroarray.csv'))}
rs=list(csv.DictReader(open(R+'data/OSD-455/GLDS-455_array_microarray_v0_runsheet.csv')))
fn={r['Sample Name']:r['Array Data File Name'] for r in rs}
for a,b in [('GSM3537693','GSM3537692'),('GSM3537708','GSM3537707')]:
    print(a,grp[a],'| holds the file of',b,grp[b],'| same group:',grp[a]==grp[b],'| file names equal:',fn[a]==fn[b])
dup=[k for k in set(fn.values()) if list(fn.values()).count(k)>1]
print('file names used twice in the run sheet:',len(dup),'of',len(fn),'rows')
print('\n== OSD-871 (second check table e4_rows.csv, group column)')
t=list(csv.DictReader(open(R+'fourth-batch-x8/checks/e4_rows.csv')))
g={x['GSM']:x['geo_title'] for x in t}
bad=[x for x in t if x['srs_ok']!='True']
cross=0
for x in bad:
    own=g[x['gsm_that_archive_says_owns_nasa_srs'].replace('GSM','GSM')]
    mine='without' in x['geo_title'].lower()
    theirs='without' in own.lower()
    if mine!=theirs: cross+=1
print('rows with wrong run',len(bad),'of',len(t),'; rows whose run belongs to a sample of the other microglia condition',cross)
