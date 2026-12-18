import sys,os
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
import json,datetime
for n in [26,193,195,263,296,542,751]:
    if not os.path.exists(f'{E}/meta/{n}.json'): print(n,'not fetched'); continue
    s=load(n); st=s['studies'][0]
    cm={c['name']:c['value'] for c in s.get('comments',[])}
    stc={c['name']:c['value'] for c in (st.get('comments') or [])}
    print(f"OSD-{n} live: submission={st['submissionDate']!r} release={st['publicReleaseDate']!r} | mission={ {k:v for k,v in {**cm,**stc}.items() if 'Mission' in k} }")
    f=json.load(open(f'{E}/files/{n}.json'))['studies'][f'OSD-{n}']['study_files']
    iso=[x for x in f if x['category']=='Study Metadata Files']
    print('    ISA zip date_updated:',[datetime.datetime.utcfromtimestamp(x['date_updated']).isoformat() for x in iso])
