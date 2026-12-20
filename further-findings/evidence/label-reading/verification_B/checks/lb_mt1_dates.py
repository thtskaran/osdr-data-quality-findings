# MT-1 isolate studies: collection date by flight prefix (IF / IIF / IIIF / F3...) in NASA's comment and in the BioSample record, across every table that has both.
import csv,glob,re,collections,datetime
T='label-reading/tables/'
def norm(s):
    for fmt in ('%d-%b-%Y','%d-%b-%y','%Y-%m-%d'):
        try: return datetime.datetime.strptime(s.strip(),fmt).date().isoformat()
        except: pass
    return s.strip()
c=collections.defaultdict(collections.Counter)
for f in sorted(glob.glob(T+'OSD-*.csv')):
    rows=list(csv.DictReader(open(f)))
    if not rows or 'biosample_attributes' not in rows[0]: continue
    for r in rows:
        m=re.search(r'Collection Date: (\d+-\w+-\d+)',r['nasa_comments']+' '+r['nasa_parameters']); b=re.search(r'collection_date: ([^|]*)',r['biosample_attributes'])
        if not (m and b): continue
        nm=r['sample_name']; pre=re.match(r'^(I{1,3}F|F\d|FJ|IIIF)',nm)
        if not pre: continue
        key=(f.split('/')[-1][:-4],pre.group(1))
        c[key][(norm(m.group(1)),b.group(1).strip())]+=1
for k in sorted(c): print(k,dict(c[k]))
