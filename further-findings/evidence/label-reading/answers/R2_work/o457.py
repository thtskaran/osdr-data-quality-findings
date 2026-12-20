import csv,re
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("label-reading/tables/OSD-457.csv",newline="")))
print([c for c in rows[0] if c.startswith("Characteristics")])
def g(a,k): return (re.search(k+r": ([^|]*)",a) or [0,""])[1].strip()
tm={"Temporal Bone":"temporal","Mandibular bone":"mandib","Spleen":"spleen","Liver":"liver","white adipose tissue":"white","brown adipose tissue":"brown","thymus":"thymus","Kidney":"kidney","Cerebrum":"cereb"}
for i,r in enumerate(rows,1):
    a=r["geo_characteristics"]
    geno={"Nrf2KO":"Nrf2KO","Wild Type":"WT"}[r["Factor Value[Genotype]"]]
    cond={"Space Flight":"Flight","Ground control":"Ground_control"}[r["Factor Value[Spaceflight]"]]
    t=r["geo_title"]; tis=r["Factor Value[Tissue]"]
    src=r["source_name"].split("_")[-1]
    ok = g(a,"genotype")==geno and g(a,"condition")==cond and tm[tis] in t.lower() and t.startswith(src) and r["geo_source_name"].lower().replace(" ","")[:3]==tm[tis][:3] or False
    mark=[]
    if g(a,"genotype")!=geno: mark.append("GENO")
    if g(a,"condition")!=cond: mark.append("COND")
    if tm[tis] not in (t+" "+r["geo_source_name"]).lower(): mark.append("TISSUE")
    if not t.startswith(src): mark.append("ID")
    ch=[r[c] for c in r if c.startswith("Characteristics") and "Material" in c]
    print(i,r["sample_name"],r["source_name"][-6:],"|",geno,cond[:2],tis[:7],"|A:",t[:22],g(a,"genotype"),g(a,"condition")[:3],g(a,"age"),"|",r["geo_source_name"][:28],"|",ch,mark if mark else "")
