import json
d=json.load(open('downloads/meta_350.json'))['study']['OSD-350']['studies'][0]
a=d['assays'][0]
print(a['filename'], len(d['materials']['samples']))
df={x['@id']:x['name'] for x in a['dataFiles']}
mat={}
for k in ('samples','otherMaterials'):
    for m in a['materials'][k]: mat[m['@id']]=m['name']
# follow chain: sample -> extract -> ... -> data file
ps=a['processSequence']
nxt={}
for p in ps:
    for i in p.get('inputs',[]):
        for o in p.get('outputs',[]): nxt.setdefault(i['@id'],set()).add(o['@id'])
def resolve(x,seen=()):
    if x in df: return [df[x]]
    r=[]
    for y in nxt.get(x,()): r+=resolve(y)
    return r
n=0
for sid,name in mat.items():
    if name in [s['name'] for s in d['materials']['samples']]:
        print(name, resolve(sid))
