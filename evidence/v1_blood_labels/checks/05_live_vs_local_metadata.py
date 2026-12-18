# Compare NASA live OSDR metadata API (fetched 2026-12-18 ~11:16 UTC) with local ISA sample tables (downloaded 2026-12-17)
import json, csv, sys
L='external/verification/v1_blood_labels/nasa_live/'
def val(v):
    if isinstance(v,dict): return v.get('annotationValue')
    return v
res={}
for n,sfile in [('152','data/OSD-152/OSD-152_metadata_OSD-152-ISA/s_OSD-152.txt'),('157','data/OSD-157/OSD-157_metadata_OSD-157-ISA/s_OSD-157.txt'),('155','data/OSD-155/OSD-155_metadata_E-GEOD-23515-v1-ISA/s_OSD-155.txt')]:
    d=json.load(open(L+f'meta_{n}.json'))['study'][f'OSD-{n}']
    st=d['studies'][0]
    cat={}
    for c in st['characteristicCategories']: cat[c['@id']]=c.get('characteristicType',{}).get('annotationValue') if isinstance(c.get('characteristicType'),dict) else c.get('characteristicType')
    fac={f['@id']:f['factorName'] for f in st['factors']}
    live={}
    for s in st['materials']['samples']:
        row={}
        for c in s.get('characteristics',[]):
            row['C:'+str(cat.get(c['category']['@id']))]=val(c.get('value'))
        for f in s.get('factorValues',[]):
            row['F:'+str(fac.get(f['category']['@id']))]=val(f.get('value'))
        live[s['name']]=row
    # local
    rows=list(csv.reader(open(sfile),delimiter='\t'))
    h=rows[0]
    print('=== OSD',n,'live samples',len(live),'local samples',len(rows)-1,'live ISA version',d.get('version'))
    keys=sorted({k for r in live.values() for k in r})
    print(' live fields:',keys)
    # compare Sex / dose / time
    def loc(row,name):
        i=[j for j,x in enumerate(h) if x==name]
        return row[i[0]] if i else None
    nd=0
    for r in rows[1:]:
        nm=r[1]
        lv=live.get(nm)
        if lv is None: print(' sample missing live:',nm); nd+=1; continue
        pairs=[]
        for lk,lc in [('C:Sex','Characteristics[Sex]'),('F:Sex','Factor Value[Sex]'),('F:Absorbed Radiation Dose','Factor Value[Absorbed Radiation Dose]'),('F:Time of Sample Collection After Treatment','Factor Value[Time of Sample Collection After Treatment]')]:
            if lk in lv and loc(r,lc) is not None:
                a=str(lv[lk]); b=str(loc(r,lc))
                if a!=b: pairs.append((lk,a,b))
        if pairs: nd+=1; print(' DIFF',nm,pairs)
    print(' samples differing live vs local (sex/dose/time):',nd)
