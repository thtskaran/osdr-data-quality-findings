"""Summarise the live OSDR record (downloaded ISA-JSON and file list) for one study: each sample with its
factor values and characteristics, and date_updated of the processed RNA-seq and metadata files.
Usage: live_record.py <osdr_meta_N.json> <osdr_files_N.json>"""
import sys
import json
import datetime

meta = json.load(open(sys.argv[1]))
files = json.load(open(sys.argv[2]))
sid = list(meta['study'].keys())[0]
st = meta['study'][sid]['studies'][0]
print('study', sid, 'version', meta['study'][sid].get('version'), 'submission', st.get('submissionDate'),
      'release', st.get('publicReleaseDate'))
# factor id -> name
fac = {f.get('@id'): f.get('factorName') for f in st.get('factors', [])}
cats = {c.get('@id'): (c.get('characteristicType') or {}).get('annotationValue') for c in st.get('characteristicCategories', [])}


def val(v):
    x = v.get('value')
    if isinstance(x, dict):
        x = x.get('annotationValue')
    u = v.get('unit')
    if isinstance(u, dict) and u.get('@id'):
        x = f"{x} [{u.get('@id').split('/')[-1]}]"
    return x

for s in st['materials']['samples']:
    fv = {fac.get((f.get('category') or {}).get('@id'), (f.get('category') or {}).get('@id')): val(f)
          for f in s.get('factorValues', [])}
    print(s.get('name'), '|', fv)

print('----- files (date_updated, UTC)')
for x in files['studies'][sid]['study_files']:
    nm = x.get('file_name', '')
    if any(k in nm for k in ('SampleTable', 'contrasts', 'differential_expression', 'runsheet',
                             'Unnormalized_Counts', 'metadata', 'ISA')):
        d = x['date_updated']
        du = datetime.datetime.fromtimestamp(float(d), datetime.UTC).strftime('%Y-%m-%d %H:%M') if str(d).replace('.', '').isdigit() else d
        print(f"{nm} | updated {du} | bytes {x.get('file_size')}")
