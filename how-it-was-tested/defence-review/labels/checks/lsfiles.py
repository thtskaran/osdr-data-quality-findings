import json,sys,glob,os
base="downloads/"
for n in sys.argv[1:]:
    p=base+n+"/files.json"
    if not os.path.exists(p) or os.path.getsize(p)<10: print(n,"missing");continue
    d=json.load(open(p))
    h=d.get('hits',{})
    # find studies structure
    def walk(o):
        if isinstance(o,dict):
            if 'file_name' in o: yield o
            for v in o.values(): yield from walk(v)
        elif isinstance(o,list):
            for v in o: yield from walk(v)
    for f in walk(d):
        nm=f['file_name']
        if 'ISA' in nm or nm.startswith('s_') or 'runsheet' in nm or 'contrasts' in nm or 'SampleTable' in nm:
            print(n,nm,f.get('date_updated') or f.get('date_created'),f.get('file_size'))
