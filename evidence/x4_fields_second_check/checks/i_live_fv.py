import sys,json,collections
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
for n in [92,74,297,771,576,525]:
    st=load(n)['studies'][0]
    fname={f['@id']:f['factorName'] for f in st['factors']}
    # factor category ids differ from factor ids; map via order is unsafe, so just count patterns
    pat=collections.Counter()
    for x in st['materials']['samples']:
        for i,fv in enumerate(x['factorValues']):
            has='value' in fv; unit='unit' in fv
            pat[(i,'value' if has else 'NO value','unit' if unit else 'no unit')]+=1
    print(n,[f['factorName'] for f in st['factors']],dict(pat))
