"""V7-A part 4: sample-ID damage (leading digits, '-' etc.) between ISA/catalogue sample names and processed tables.
For each study: sample names in catalogue/samples.csv vs columns of normalised expression / DE header vs SampleTable first column."""
import csv, glob, os, re, collections
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
cat=collections.defaultdict(set)
for r in csv.DictReader(open(ROOT+'/catalogue/samples.csv',encoding='utf-8')): cat[r['study']].add(r['sample'])
def mk(s):
    s=re.sub(r'[^A-Za-z0-9._]','.',s)
    if not re.match(r'^([A-Za-z]|\.(?![0-9]))',s): s='X'+s
    return s
rows=[]
for sf in sorted(glob.glob(ROOT+'/data/OSD-*/*SampleTable*.csv')):
    osd=sf.split('/')[-2]
    r=list(csv.reader(open(sf,newline='',encoding='utf-8',errors='replace')))
    ids=[x[0] for x in r[1:] if x]
    c=cat.get(osd,set())
    if not c: rows.append((osd,os.path.basename(sf),'no_catalogue_samples',len(ids),'','')); continue
    notin=[i for i in ids if i not in c]
    mapped=[i for i in notin if any(mk(s)==i for s in c)]
    other=[i for i in notin if i not in mapped]
    # damaged where original != mk-version
    changed=[s for s in c if mk(s)!=s]
    rows.append((osd,os.path.basename(sf),'ok' if not notin else 'mismatch',len(ids),';'.join(mapped[:5]),';'.join(other[:5])))
cnt=collections.Counter(r[2] for r in rows); print(cnt)
with open(OUT+'checks/a4_sample_id_damage.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['study','file','status','n_ids','ids_changed_by_make_names_examples','ids_not_found_examples']); w.writerows(rows)
for r in rows:
    if r[2]!='ok': print(r)
