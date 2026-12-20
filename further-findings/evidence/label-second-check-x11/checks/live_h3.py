import json
d=json.load(open('downloads/meta_128.json'))['study']['OSD-128']['studies'][0]
for s in d['materials']['samples']:
    if s['name'] in ('GSM502123','GSM502332','GSM502122','GSM502348'):
        print(s['name'],[ (f.get('value') if not isinstance(f.get('value'),dict) else f['value'].get('annotationValue'), f.get('unit',{}).get('annotationValue') if isinstance(f.get('unit'),dict) else '') for f in s['factorValues']])
