import json
d=json.load(open('downloads/meta_192.json'))['study']['OSD-192']['studies'][0]
a=d['assays'][0]
df={x['@id']:x['name'] for x in a['dataFiles']}
for p in a['processSequence']:
    for o in p.get('outputs',[]):
        if o['@id'] in df:
            print(df[o['@id']],'<-',[i['@id'] for i in p['inputs']], p.get('name'))
sm={x['@id']:x['name'] for x in a['materials']['otherMaterials']+a['materials']['samples']}
print(sm and list(sm.items())[:2])
