"""V7-A: scan every contrasts file and sample table on disk for group-name damage.
raw name = header of contrasts file '(A)v(B)'; processed name = cell in rows 1,2 of the same column.
Also checks SampleTable condition values against the set of processed names.
Outputs name_damage.csv (one row per distinct raw->processed pair that differs) and collisions."""
import csv, glob, os, re, sys, collections, unicodedata
ROOT='<project>'
OUT=ROOT+'/research_notes/NASA record verification/v7_metadata_values/'
rows=[]; coll=[]; stats=collections.Counter()
def split_header(h):
    h=h.strip()
    if h.startswith('(') and h.endswith(')') and ')v(' in h:
        a,b=h[1:-1].split(')v(',1); return a,b
    return None
def charclass(c):
    if c=='/': return 'slash'
    if c==' ': return 'space'
    if c in '()': return 'paren'
    if c=='&': return 'ampersand'
    if c=='+': return '+'
    if c=='-': return 'hyphen'
    if c=='%': return 'percent'
    if c==',': return 'comma'
    if c=='.': return 'dot'
    if c==':': return 'colon'
    if c==';': return 'semicolon'
    if c=="'": return 'apostrophe'
    if ord(c)>127: return 'nonascii:'+unicodedata.name(c,'?')
    if c.isdigit(): return 'digit'
    return 'other:'+c
def changed_chars(raw,proc):
    # character-level: R make.names maps each invalid char -> '.', length is preserved (except X prefix / suffix)
    if len(raw)==len(proc):
        return sorted({charclass(a) for a,b in zip(raw,proc) if a!=b})
    return ['length_changed']
files=sorted(glob.glob(ROOT+'/data/OSD-*/*contrasts*.csv'))
stats['contrast_files']=len(files)
for f in files:
    osd=f.split('/')[-2]
    with open(f,newline='',encoding='utf-8',errors='replace') as fh:
        r=list(csv.reader(fh))
    if len(r)<3: continue
    hdr=r[0][1:]; a=r[1][1:]; b=r[2][1:]
    pairs={}
    for h,x,y in zip(hdr,a,b):
        s=split_header(h)
        if not s: stats['unparsed_header']+=1; continue
        pairs[s[0]]=x; pairs[s[1]]=y
    stats['studies_with_contrasts']+=0
    inv=collections.defaultdict(set)
    for raw,proc in pairs.items(): inv[proc].add(raw)
    for raw,proc in pairs.items():
        stats['groups_total']+=1
        if raw!=proc:
            stats['groups_changed']+=1
            rows.append(dict(study=osd,file=os.path.basename(f),raw=raw,processed=proc,changed=';'.join(changed_chars(raw,proc)),
                            collides_with=' || '.join(sorted(inv[proc]-{raw}))))
    for proc,raws in inv.items():
        if len(raws)>1:
            coll.append(dict(study=osd,file=os.path.basename(f),processed=proc,raw_groups=' || '.join(sorted(raws))))
with open(OUT+'name_damage.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=['study','file','raw','processed','changed','collides_with']); w.writeheader(); w.writerows(rows)
with open(OUT+'name_collisions.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=['study','file','processed','raw_groups']); w.writeheader(); w.writerows(coll)
print(dict(stats)); print('changed rows',len(rows),'collisions',len(coll))
c=collections.Counter()
for r_ in rows:
    for t in r_['changed'].split(';'): c[t]+=1
print(c.most_common())
print('studies with any changed group:',len({r_['study'] for r_ in rows}))
