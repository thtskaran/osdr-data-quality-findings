import csv,re,sys
csv.field_size_limit(10**9)
s=sys.argv[1]
rows=list(csv.DictReader(open(f"label-reading/tables/{s}.csv",newline="")))
print([c for c in rows[0] if c.startswith(("Characteristics","Factor"))])
for i,r in enumerate(rows,1):
    org=r.get("Characteristics[Organism]","") or r.get("Characteristics[organism]","")
    st=(re.search(r"strain: ([^|]*)",r["biosample_attributes"]) or [0,""])[1].strip()
    ex=r["ena_experiment_title"]; 
    m=re.search(r"WGS of ISS Fungi, MT-2: (.*?) (\S+)$",ex) 
    eorg,est=(m.group(1),m.group(2)) if m else (ex[-50:],"")
    fvs=[r[c] for c in r if c.startswith("Factor")]
    flag=""
    if i>=51 or org not in ex or st!=r["source_name"]: print(i,r["sample_name"],"|",org,"|",fvs,"| bs strain",st,"| ena:",eorg,est,"| bs title:",r["biosample_title"][:25], "FLAG" if (org not in ex or fvs[0]!=st or st!=r["sample_name"]) else "")
