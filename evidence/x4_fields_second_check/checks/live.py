import json, os, pandas as pd
ROOT='<project>'
E=ROOT+'/external/verification/x4_fields_second_check'
def load(n):
    d=json.load(open(f'{E}/meta/{n}.json'))
    return d['study'][f'OSD-{n}']
def flat(n):
    """one row per sample: characteristics, factors, and parameter values of every process leading to it."""
    s=load(n); st=s['studies'][0]
    catname={c['@id']:c['characteristicType']['annotationValue'] for c in st['characteristicCategories']}
    pname={}
    for p in st['protocols']:
        for pp in p.get('parameters',[]):
            pname[pp['@id']]=pp['parameterName']['annotationValue']
    unitname={}
    for u in st.get('unitCategories',[]): unitname[u['@id']]=u['annotationValue']
    fname={f['@id']:f['factorName'] for f in st['factors']}
    rows={}
    src={x['@id']:x for x in st['materials']['sources']}
    smp={x['@id']:x for x in st['materials']['samples']}
    def val(v):
        if isinstance(v,dict): return v.get('annotationValue')
        return v
    for sid,x in smp.items():
        r={'Sample Name':x['name']}
        for ch in x.get('characteristics',[]):
            r['C:'+catname.get(ch['category']['@id'],ch['category']['@id'])]=val(ch['value'])
        for fv in x.get('factorValues',[]):
            r['F:'+fname.get(fv['category']['@id'],fv['category']['@id'])]=val(fv['value'])
        rows[sid]=r
    for sid,x in src.items():
        pass
    # sources characteristics
    srcrows={}
    for sid,x in src.items():
        r={}
        for ch in x.get('characteristics',[]):
            r['C:'+catname.get(ch['category']['@id'],ch['category']['@id'])]=val(ch['value'])
        srcrows[sid]=r
    procs={p['@id']:p for p in st['processSequence']}
    def pv_of(p):
        pv={}
        for q in p.get('parameterValues',[]):
            nm=pname.get(q['category']['@id'],q['category']['@id'])
            pv['P:'+nm]=val(q['value'])
        for c in p.get('comments',[]):
            pv['PC:'+c['name']]=c['value']
        return pv
    for p in st['processSequence']:
        if not p.get('inputs'): continue
        pv={}
        q=p; seen=set()
        while q is not None and q['@id'] not in seen:
            seen.add(q['@id']); pv.update({k:v for k,v in pv_of(q).items()})
            nx=q.get('nextProcess')
            q=procs.get(nx['@id']) if nx else None
        for i in p['inputs']:
            if i['@id'] in rows: rows[i['@id']].update(pv)
    # source characteristics via derivesFrom
    for sid,x in smp.items():
        for d in x.get('derivesFrom',[]):
            if d['@id'] in srcrows:
                for k,v in srcrows[d['@id']].items(): rows[sid].setdefault(k,v)
                rows[sid]['Source']=src[d['@id']]['name']
    return pd.DataFrame(list(rows.values()))
