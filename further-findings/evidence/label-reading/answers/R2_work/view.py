import csv,sys,re
csv.field_size_limit(10**9)
L="label-reading/tables/"
s=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 1; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
if a==1: print(open(L+s+".txt").read())
rows=list(csv.DictReader(open(L+s+".csv",newline="")))
drop={"biosample_admin_fields","study","nasa_sample_file","nasa_archive_accessions","archive_records_found","nasa_accessions_without_record","geo_organism","biosample_organism","ena_organism","biosample_found_via","ena_accessions"}
cols=[c for c in rows[0].keys() if c not in drop]
const={c:rows[0][c] for c in cols if all(r[c]==rows[0][c] for r in rows)}
if a==1: print("(a field not printed = same as previous row)");print("CONSTANT:",{c:v[:300] for c,v in const.items() if v})
intern={}
PREV={}
CUR=[0]
def it(v):
    v=v.strip()
    if len(v)<45: return v
    if v in intern and intern[v][1]>=a-0 and intern[v][1]<=CUR[0] and (intern[v][1]>=a or False):
        return "@%d"%intern[v][0]
    if v in intern and intern[v][1]>=a:
        return "@%d"%intern[v][0]
    n=len(intern)+1
    intern[v]=(n,CUR[0])
    return "@%d{%s}"%(n,v)
def sh(c):
    for x,y in [("Characteristics","Ch"),("Factor Value","FV"),("biosample_","bs_"),("geo_","g_"),("ena_","e_"),("nasa_","n_")]: c=c.replace(x,y)
    return c
for i,r in enumerate(rows):
    CUR[0]=i+1
    arch=[r[c].strip() for c in cols if c.startswith(("geo_","biosample_","ena_")) and r[c].strip()]
    out=[]
    na=r["nasa_archive_accessions"]
    if ";" in na: out.append("n_acc="+na)
    seen=set()
    for c in cols:
        if c in const: continue
        v=r[c].replace("\n"," / ").strip()
        if not v: continue
        if c=="nasa_comments":
            blob=" ".join(arch).replace("\n"," / ")
            keep=[]
            for p in re.split(r"; (?=[A-Za-z_ \[\]]+: )",v):
                val=p.split(": ",1)[-1].strip()
                if p.startswith("Original Submitted Sample Name") or (val and val in blob): continue
                keep.append(it(p))
            v="; ".join(keep)
            if not v: continue
        elif not c.startswith(("geo_","biosample_","ena_","Factor")) and c not in ("sample_name","source_name") and len(v)>=8 and v in " ".join(arch).replace("\n"," / "):
            v="≡arch"
        elif c.startswith(("geo_","biosample_","ena_")) or c=="nasa_parameters":
            if c!="geo_accession" and v in seen: v="≡"
            else:
                seen.add(v); v=it(v) if c!="geo_accession" else v
        if i+1<a or i+1>b: continue
        raw=r[c]
        if c not in ("geo_accession","sample_name","source_name") and not c.startswith("Factor") and PREV.get(c)==raw and c.startswith(("geo_","biosample_","ena_","nasa_")):
            continue
        PREV[c]=raw
        out.append(f"{sh(c)}={v}")
    if a<=i+1<=b: print(f"[{i+1}] "+" | ".join(out))
