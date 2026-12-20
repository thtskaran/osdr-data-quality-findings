import json,sys
n=sys.argv[1]
d=json.load(open(f'downloads/meta_{n}.json'))['study'][f'OSD-{n}']['studies'][0]
for s in d['materials']['samples']:
    fv=[(f['value']['annotationValue'] if isinstance(f['value'],dict) else f['value']) for f in s.get('factorValues',[])]
    print(s['name'],'|',fv)
for a in d['assays']:
    for df in a.get('dataFiles',[])[:0]: pass
