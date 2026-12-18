import sys,json,collections
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
for n in [92,74]:
    st=load(n)['studies'][0]
    units={u['@id']:u['annotationValue'] for u in st['unitCategories']}
    d=collections.defaultdict(collections.Counter)
    for x in st['materials']['samples']:
        for fv in x['factorValues']:
            v=fv.get('value'); v=v.get('annotationValue') if isinstance(v,dict) else v
            u=units.get(fv.get('unit',{}).get('@id')) if 'unit' in fv else None
            d[fv['category']['@id'][:6]][(v,u)]+=1
    print('== OSD',n,'(live meta JSON, sample factorValues, grouped by category id)')
    for k,c in d.items(): print(' ',k,dict(c))
