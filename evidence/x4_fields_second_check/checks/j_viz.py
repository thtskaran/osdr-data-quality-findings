import json,os
E='<project>/external/verification/x4_fields_second_check/viz/'
for n in [20,36,46,55,56,107,124,127,140,157,159,190,39,94]:
    p=E+f'{n}.json'
    if not os.path.exists(p) or os.path.getsize(p)==0: print(n,'missing'); continue
    d=json.load(open(p))[f'OSD-{n}']['metadata']
    print(n,'organism=',repr(d.get('organism')),'| material type=',repr(d.get('material type')),'| characteristics=',repr(d.get('characteristics'))[:150])
