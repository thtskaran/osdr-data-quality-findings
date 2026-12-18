"""V7-A part 2: do the DE tables' column headers carry raw or mangled group names? Compare against contrasts file (raw header, mangled cells)
and SampleTable condition values. One row per DE file."""
import csv, glob, os, re, collections
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
def groups_from_header(cols):
    g=set(); n=0
    for c in cols:
        m=re.match(r'^(Log2fc|Stat|T\.stat|P\.value|Adj\.p\.value)_\((.*)\)v\((.*)\)$',c)
        if m: g.add(m.group(2)); g.add(m.group(3)); n+=1
    return g,n
res=[]
for f in sorted(glob.glob(ROOT+'/data/OSD-*/*differential_expression*.csv')):
    d=os.path.dirname(f); osd=d.split('/')[-1]
    with open(f,newline='',encoding='utf-8',errors='replace') as fh:
        hdr=next(csv.reader(fh))
    g,n=groups_from_header(hdr)
    # companion contrasts file: same name with differential_expression->contrasts
    cf=f.replace('differential_expression','contrasts')
    raw=set(); proc=set()
    if os.path.exists(cf):
        r=list(csv.reader(open(cf,newline='',encoding='utf-8',errors='replace')))
        for h,x,y in zip(r[0][1:],r[1][1:],r[2][1:]):
            m=re.match(r'^\((.*)\)v\((.*)\)$',h)
            if m: raw|={m.group(1),m.group(2)}; proc|={x,y}
    sf=f.replace('differential_expression','SampleTable')
    cond=set()
    if os.path.exists(sf):
        r=list(csv.reader(open(sf,newline='',encoding='utf-8',errors='replace')))
        cond={row[1] for row in r[1:] if len(row)>1}
    res.append(dict(study=osd,file=os.path.basename(f),n_contrast_cols=n,n_groups_hdr=len(g),
        hdr_eq_contrasts_raw=(g==raw) if raw else '',hdr_eq_contrasts_processed=(g==proc) if proc else '',
        hdr_eq_sampletable=(g==cond) if cond else '',has_contrasts=bool(raw),has_sampletable=bool(cond),
        sampletable_eq_contrasts_processed=(cond==proc) if cond and proc else ''))
with open(OUT+'checks/a2_de_header_names.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
c=collections.Counter()
for r in res:
    for k in ['hdr_eq_contrasts_raw','hdr_eq_contrasts_processed','hdr_eq_sampletable','sampletable_eq_contrasts_processed']:
        c[(k,r[k])]+=1
for k,v in sorted(c.items(),key=str): print(k,v)
print(len(res),'DE files; with 0 contrast cols:',sum(1 for r in res if r['n_contrast_cols']==0))
