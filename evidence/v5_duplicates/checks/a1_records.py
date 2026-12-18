# V5-A: record-level comparison of OSD-46 and OSD-320 (local copy)
import json,re,csv,sys
d={n:json.load(open(f'catalogue/dossiers/OSD-{n}.json')) for n in (46,320)}
norm=lambda s:re.sub(r"[^a-z0-9 ]","",re.sub(r"\s+"," ",s.lower()))
print("title equal:",d[46]['title']==d[320]['title'])
a,b=norm(d[46]['description']),norm(d[320]['description'])
print("description equal after stripping punctuation/case:",a==b,len(a),len(b))
if a!=b:
    import difflib
    for op in difflib.SequenceMatcher(None,a,b).get_opcodes():
        if op[0]!='equal': print(op,repr(a[op[1]-20:op[2]+20]),'|',repr(b[op[3]-20:op[4]+20]))
rows={n:[r for r in csv.DictReader(open('catalogue/samples.csv')) if r['study']==f'OSD-{n}'] for n in (46,320)}
for n in rows: print(n,len(rows[n]))
s46=[r['sample'] for r in rows[46]]; s320=[r['sample'] for r in rows[320]]
print("sample name set equal:",set(s46)==set(s320), "common",len(set(s46)&set(s320)))
print("only46",sorted(set(s46)-set(s320))[:50]);print("only320",sorted(set(s320)-set(s46))[:50])
print(s46[:5],s320[:5])
