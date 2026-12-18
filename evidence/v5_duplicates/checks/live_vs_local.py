# Compare live NASA file listings (fetched 2026-12-18) with the local manifest (downloaded 2026-12-17), and live ISA/meta fields.
import json,sys,collections
L='external/verification/v5_duplicates/live/'
local=collections.defaultdict(dict)
for l in open('manifest/files.jsonl'):
    d=json.loads(l); local[d['study']][d['file_name']]=(d['file_size'],d['date_updated'])
for n in sys.argv[1:]:
    f=json.load(open(L+f'OSD-{n}/files.json'))
    st=f['studies'][f'OSD-{n}']; fl=st['study_files']
    print(f"OSD-{n}: live file_count={st.get('file_count')} listed={len(fl)} page_total={f.get('page_total')} page_size={f.get('page_size')}; local={len(local['OSD-'+n])}")
    live={x['file_name']:(x['file_size'],x['date_updated']) for x in fl}
    lo=local['OSD-'+n]
    print("   only live:",len(set(live)-set(lo)),"only local:",len(set(lo)-set(live)),"size differs:",sum(1 for k in live if k in lo and live[k][0]!=lo[k][0]),"date differs:",sum(1 for k in live if k in lo and live[k][1]!=lo[k][1]))
    m=json.load(open(L+f'OSD-{n}/meta.json'))['study'][f'OSD-{n}']
    s=m['studies'][0]
    print("   live title:",s['title'][:90],'| release:',s.get('publicReleaseDate'),'| accession:',[c['value'] for c in s['comments'] if c['name']=='Data Source Accession'])
