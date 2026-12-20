import csv,re
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("label-reading/tables/OSD-354.csv",newline="")))
print([c for c in rows[0] if c.startswith("Characteristics")])
st={"before training and unloading":"PRE","after training and before unloading":"POST","after training and unloading":"POSTU"}
out=[]
for i,r in enumerate(rows,1):
    a=r["geo_characteristics"]
    g=lambda k:(re.search(k+r": ([^|]*)",a) or [None,""])[1].strip()
    age={"18-39 year":"Y","40-60 year":"O"}.get(r["Factor Value[Age]"],r["Factor Value[Age]"])
    s=st[r["Factor Value[Hindlimb Unloading]"]]
    ag=g("age group"); ts=g("training status")
    ts2={"PRE":"PRE","POST":"POST","POST_Unloading":"POSTU"}.get(ts,ts)
    flag="" if (ts2==s and ag[:1].upper()==age and r["geo_title"]==r["sample_name"] or r["geo_title"]==r["source_name"]) else " <<<"
    others=[c for c in rows[0] if c.startswith("Characteristics")]
    out.append(f"{i} {r['sample_name']}|{r['source_name']}|{age} {s}|A:{ag[:3]} {ts}|{r['geo_title']}|{'|'.join(r[c] for c in others)[:40]}|{g('tissue')[:8]}{flag}")
print("\n".join(out))
