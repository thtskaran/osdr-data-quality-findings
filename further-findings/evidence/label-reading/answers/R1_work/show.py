import csv,sys,re
csv.field_size_limit(10**9)
L="label-reading/tables/"
s=sys.argv[1]; lo=int(sys.argv[2]) if len(sys.argv)>2 else 0; hi=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
rows=list(csv.DictReader(open(L+s+".csv",newline="",encoding="utf-8")))
skip={"study","nasa_sample_file","nasa_archive_accessions","archive_records_found","nasa_accessions_without_record","biosample_found_via","biosample_admin_fields","source_name"}
cols=[c for c in rows[0] if c not in skip]
const={c:rows[0][c] for c in cols if len({r[c] for r in rows})==1 and rows[0][c]}
from collections import Counter
segc={}
for c in ("nasa_parameters","nasa_comments"):
    cnt=Counter()
    for r in rows:
        for x in set(r[c].split("; ")): cnt[x]+=1
    segc[c]={x for x,n in cnt.items() if n==len(rows)}
    const.pop(c,None)
print("SEGCONST",{c:"; ".join(sorted(v))[:600] for c,v in segc.items()})
print("N",len(rows),"CONST",{k:v[:300] for k,v in const.items()})
def sh(c):
    c=c.replace('Characteristics','Ch').replace('Factor Value','FV').replace('geo_characteristics','G.ch').replace('nasa_comments','NC').replace('nasa_parameters','NP')
    return c.replace('biosample_','B.').replace('geo_','G.').replace('ena_','E.')
prev={}
for i,r in enumerate(rows[lo:hi],lo):
    arch=re.sub(r"\s+"," "," ".join(r[c] for c in r if c.startswith(("geo_","biosample_","ena_"))).lower())
    out=[]
    for c in cols:
        v=r[c]
        if not v or c in const: continue
        v=v.replace("\n"," / ")
        if c=="nasa_parameters":
            v="; ".join(x for x in v.split("; ") if x not in segc[c])
            if not v: continue
            v=v[:220]
        if c=="nasa_comments":
            v=re.sub(r"Original Submitted Sample Name: \S+( extract \d)?(; )?","",v)
            segs=[x for x in v.split("; ") if x not in segc[c]]
            keep=[]
            for x in segs:
                m=re.match(r"Comment \[(.*?)\]: (.*)",x)
                if m and re.sub(r'\s+',' ',m.group(2).strip().lower()) in arch: keep.append(f"[{m.group(1)}=geo]")
                else: keep.append(x)
            v="; ".join(keep)
            if all(k.endswith("=geo]") for k in keep): continue
        if c=="sample_name" and v.lower() in arch and False: pass
        if len(v)>200: v=v[:200]+f"...(+{len(v)-200})"
        if prev.get(c)==v and c not in ("sample_name",) and len(v)>16: v="~"
        else: prev[c]=v
        if v=="~": continue
        out.append(f"{sh(c)}={v}")
    print(i,"|"," | ".join(out))
