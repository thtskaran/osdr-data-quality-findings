import csv,re
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("label-reading/tables/OSD-722.csv",newline="")))
print([c for c in rows[0] if c.startswith(("Characteristics","Factor"))])
for i,r in enumerate(rows,1):
    t=r["geo_title"]; a=r["geo_characteristics"]
    g=r["Factor Value[Microgravity Simulation]"]; tr=r["Factor Value[Treatment]"]; tm=r["Factor Value[Time]"]
    exp_g={"1G by RWV":"Gravity","uG by RWV":"Microgravity"}.get(g,g)
    exp_tr={"Non-treated":"apo","Inoculated with V. fischeri.":"sym"}.get(tr,tr)
    m=re.match(r"(\w+) (\d+)h (\w+) ?(\d)?",t)
    other=[r[c] for c in r if c.startswith("Characteristics") and r[c] and c not in("Characteristics[Organism]",)]
    bad=[]
    if not m: bad.append("NOPARSE")
    else:
        if m.group(1)!=exp_g: bad.append("GRAV")
        if m.group(3)!=exp_tr: bad.append("TREAT")
        if m.group(2)+" hour"!=tm: bad.append("TIME")
    code=r["geo_description"] if False else ""
    print(i,r["sample_name"],"|",g,"|",tr[:5],"|",tm,"|A:",t,"|",re.search(r"treatment: ([^|]*)",a).group(1).strip(),"|",r["geo_source_name"][:25],"|",bad if bad else "",other[:3] if bad else "")
