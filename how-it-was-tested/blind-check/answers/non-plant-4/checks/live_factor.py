import json,sys,collections
# usage: live_factor.py metafile factorname_substring
d=json.load(open(sys.argv[1]))
def walk(o):
    if isinstance(o,dict):
        yield o
        for v in o.values(): yield from walk(v)
    elif isinstance(o,list):
        for v in o: yield from walk(v)
st=None
for o in walk(d):
    if 'factors' in o and 'materials' in o: st=o;break
fac={f['@id']:f['factorName'] for f in st['factors']}
cnt=collections.Counter()
sp={}
for s in st['materials']['samples']:
    fv={}
    for f in s.get('factorValues',[]):
        n=fac.get(f['category']['@id'],'?'); v=f.get('value',{}).get('annotationValue','') ; u=f.get('unit')
        fv[n]=v
    cnt[tuple(sorted(fv.items()))]+=1
for k,v in sorted(cnt.items()): print(v,k)
