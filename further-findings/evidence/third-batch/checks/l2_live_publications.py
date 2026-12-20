# Publications listed by OSDR's live metadata API (fetched 2026-12-19) against the local dossiers (downloaded 17 Dec 2026).
import json, os
T='downloads/'
want=[47,137,168,188,283,297,172,189,266,318,25,352,201,214,689,420,530]
for n in want:
    p=T+f'{n}.json'
    if not os.path.exists(p): print(n,'not fetched'); continue
    try: d=json.load(open(p))
    except Exception as e: print(n,'unreadable',e); continue
    st=d['study'][f'OSD-{n}']; s0=st['studies'][0]
    live=sorted(str(x.get('pubMedID')) for x in s0.get('publications',[]))
    loc=json.load(open(f'catalogue/dossiers/OSD-{n}.json'))
    loc_p=sorted(str(x.get('pmid')) for x in loc['publications'])
    print(f'OSD-{n}: live {live} | local {loc_p} | same: {live==loc_p}')
    print('    title (live):',s0.get('title','')[:100])
