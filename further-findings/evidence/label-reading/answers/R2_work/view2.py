import csv,sys,re
csv.field_size_limit(10**9)
L="label-reading/tables/"
s=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); W=int(sys.argv[4]) if len(sys.argv)>4 else 160
rows=list(csv.DictReader(open(L+s+".csv",newline="")))
fv=[c for c in rows[0] if c.startswith("Factor Value")]
extra=[c for c in rows[0] if c.startswith("Characteristics") and len({r[c] for r in rows})>1]
arch=["geo_title","geo_source_name","geo_characteristics","geo_description","biosample_title","biosample_sample_name","biosample_attributes","ena_sample_title","ena_experiment_title","ena_experiment_alias","ena_library_name"]
def cl(v): return re.sub(r"\s+"," ",v).strip()
for i,r in enumerate(rows,1):
    if not a<=i<=b: continue
    n=" ; ".join(cl(r[c]) for c in fv+extra if r[c])
    seen=[]
    out=[]
    for c in arch:
        if c.startswith("ena_experiment") and r["geo_title"]: continue
        v=cl(r[c])
        if v and v not in seen and not any(v in x for x in seen):
            seen.append(v); out.append(c.split("_",1)[0][:2]+":"+v[:W])
    print(f"[{i}] {r['sample_name'][-26:]} | {r['source_name'][-34:]} | N: {n} | "+" | ".join(out))
