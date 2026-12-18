import sys,json,glob,os,collections
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
tot=0
for p in sorted(glob.glob(E+'/meta/[0-9]*.json'),key=lambda p:int(os.path.basename(p)[:-5])):
    n=int(os.path.basename(p)[:-5])
    try: st=load(n)['studies'][0]
    except Exception as e: print(n,'unreadable'); continue
    c=collections.Counter()
    for x in st['materials']['samples']:
        for fv in x['factorValues']:
            if 'value' not in fv and 'unit' in fv: c['unit_only']+=1
            elif 'value' in fv: c['with_value']+=1
            else: c['neither']+=1
    print(n,dict(c))
