import sys,re,json
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
from live import load
import pandas as pd
studies=[20,36,46,55,56,107,124,127,140,157,159,190]
extra=[39,94]
def norm(c): return re.sub(r'\s+',' ',c.strip().strip('"'))
for n in studies+extra:
    try: s=load(n)
    except Exception as e: print(n,'no live meta',e); continue
    st=s['studies'][0]
    cats=[c['characteristicType']['annotationValue'] for c in st['characteristicCategories']]
    smp=st['materials']['samples']
    # live: for each category, number of samples carrying a value
    cnt={}
    cmap={c['@id']:c['characteristicType']['annotationValue'] for c in st['characteristicCategories']}
    for x in smp:
        for ch in x.get('characteristics',[]):
            cnt[cmap.get(ch['category']['@id'])]=cnt.get(cmap.get(ch['category']['@id']),0)+1
    # also sources
    scnt={}
    for x in st['materials']['sources']:
        for ch in x.get('characteristics',[]):
            scnt[cmap.get(ch['category']['@id'])]=scnt.get(cmap.get(ch['category']['@id']),0)+1
    # local table
    f=isa_files(n,'s')[0]
    df=pd.read_csv(f,sep='\t',dtype=str,keep_default_na=False,quotechar='"')
    loc_ch=[c for c in df.columns if re.match(r'^"?Characteristics',c)]
    print(f'== OSD-{n}: live samples={len(smp)} sources={len(st["materials"]["sources"])} local rows={len(df)}')
    print('   live characteristic categories:',cats)
    print('   live sample-level counts:',cnt,'| source-level counts:',scnt)
    for c in loc_ch:
        inner=re.match(r'^"?Characteristics\s*\[(.*)\]"?',c).group(1)
        spaced=bool(re.match(r'^"?Characteristics\s+\[',c))
        nonblank=(df[c].str.strip()!='').sum()
        live_has=any(norm(inner).lower()==norm(k).lower() for k in cats)
        n_live=max(cnt.get(k,0)+scnt.get(k,0) for k in cats if norm(inner).lower()==norm(k).lower()) if live_has else 0
        print(f'   local column {c!r:45} spaced={spaced!s:5} nonblank_local={nonblank:3} in_live_categories={live_has!s:5} live_values={n_live}')
