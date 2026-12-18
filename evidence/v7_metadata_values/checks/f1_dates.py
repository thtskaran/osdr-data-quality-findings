"""V7-F: scan all studies' ISA investigation files for impossible orders of dates:
submission, public release, Mission Start/End (Comment[Mission Start/End] in US m/d/Y), plus Comment dates that exist.
Flags: END_BEFORE_START, RELEASE_BEFORE_SUBMISSION, RELEASE_BEFORE_MISSION_START, RELEASE_BEFORE_MISSION_END, SUBMISSION_BEFORE_MISSION_START,
SUBMISSION_EQUALS_RELEASE_BEFORE_2013 (informational), UNPARSEABLE."""
import csv, glob, re, datetime, collections
ROOT='<project>'
D=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
def p1(s):
    s=s.strip().strip('"')
    if not s: return None,''
    for f in ('%d-%b-%Y','%d-%b-%y','%b-%d-%Y','%d-%B-%Y','%Y-%m-%d','%m/%d/%Y','%m/%d/%y'):
        try:
            d=datetime.datetime.strptime(s,f).date()
            if d.year>2100: return 'BAD',s
            return d,''
        except: pass
    return 'BAD',s
def p(s,fmt_pref='us'):
    """returns list of dates (multi-date fields allowed), flag BAD if any token fails"""
    toks=[t for t in re.split(r',\s*(?=\d|[A-Za-z]{3}-)',s.strip()) if t.strip()] if s.strip() else []
    out=[]
    for t in toks:
        d,_=p1(t)
        out.append(d)
    return out,''
rows=[]; stats=collections.Counter()
for f in sorted(glob.glob(ROOT+'/data/OSD-*/OSD-*ISA*/i_*.txt')):
    osd=f.split('/')[-3]
    kv={}
    for l in open(f,encoding='utf-8',errors='replace'):
        parts=l.rstrip('\n').split('\t')
        k=parts[0]; v=parts[1] if len(parts)>1 else ''
        if k in('Study Submission Date','Study Public Release Date','Comment[Mission Start]','Comment[Mission End]','Investigation Submission Date','Investigation Public Release Date') and k not in kv: kv[k]=v
    subL,_=p(kv.get('Study Submission Date','')); relL,_=p(kv.get('Study Public Release Date',''))
    msL,_=p(kv.get('Comment[Mission Start]','')); meL,_=p(kv.get('Comment[Mission End]',''))
    ok=lambda x: isinstance(x,datetime.date)
    flags=[]
    for nm,L in(('sub',subL),('rel',relL),('ms',msL),('me',meL)):
        if any(x=='BAD' for x in L): flags.append('UNPARSEABLE_'+nm)
    g=lambda L:[x for x in L if ok(x)]
    sub=g(subL)[0] if g(subL) else None; rel=g(relL)[0] if g(relL) else None
    msg=g(msL); meg=g(meL)
    if sub and rel and rel<sub: flags.append('RELEASE_BEFORE_SUBMISSION')
    for i,(a,b) in enumerate(zip(msL,meL)):
        if ok(a) and ok(b) and b<a: flags.append('MISSION_END_BEFORE_START')
    if rel and msg and rel<min(msg): flags.append('RELEASE_BEFORE_EARLIEST_MISSION_START')
    if rel and meg and rel<max(meg) and not(msg and rel<min(msg)) : flags.append('RELEASE_BEFORE_LATEST_MISSION_END(info)')
    if sub and msg and sub<min(msg): flags.append('SUBMISSION_BEFORE_EARLIEST_MISSION_START')
    if sub and rel and sub==rel and rel<datetime.date(2014,1,1): flags.append('INFO_SUBMISSION_EQUALS_RELEASE_PRE2014')
    if rel and rel>datetime.date(2026,12,18): flags.append('INFO_RELEASE_IN_FUTURE')
    a3=a4=''
    ms=msg; me=meg
    stats['studies']+=1
    if not kv.get('Study Public Release Date'): stats['no_release']+=1
    if not kv.get('Study Submission Date'): stats['no_submission']+=1
    if ms: stats['with_mission_dates']+=1
    rows.append(dict(study=osd,submission=kv.get('Study Submission Date',''),release=kv.get('Study Public Release Date',''),mission_start=kv.get('Comment[Mission Start]',''),mission_end=kv.get('Comment[Mission End]',''),flags=';'.join(flags),note=' '.join(x for x in (a3,a4) if x)))
with open(D+'checks/f1_all_dates.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
bad=[r for r in rows if r['flags']]
with open(D+'date_problems.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(bad)
print(dict(stats)); c=collections.Counter(fl for r in bad for fl in r['flags'].split(';')); print(c)
for r in bad:
    if not r['flags'].startswith('INFO') or 'RELEASE' in r['flags'] or 'MISSION' in r['flags']: print(r)
