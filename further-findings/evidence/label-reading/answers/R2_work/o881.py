import csv,re,sys
csv.field_size_limit(10**9)
rows=list(csv.DictReader(open("label-reading/tables/OSD-881.csv",newline="")))
print([c for c in rows[0] if c.startswith(("Characteristics","Factor"))]); print([c for c in rows[0] if c.startswith("ena")])
def g(a,k): return (re.search(k+r": ([^|]*)",a) or [0,""])[1].strip()
cnt={}
for i,r in enumerate(rows,1):
    a=r["geo_characteristics"]
    sx=r["Factor Value[Sex]"][0].lower(); df="Western" if r["Factor Value[Diet]"].startswith("W") else "Normal"
    ir=r["Factor Value[Ionizing Radiation]"]
    exp_field={"mixed radiation":"Mix","sham-irradiated":"Sham","cesium-137 gamma radiation":"Gamma"}[ir]
    bad=[]
    if g(a,"Sex")[0]!=sx: bad.append("SEX")
    if g(a,"diet")!=df: bad.append("DIET")
    if g(a,"field")!=exp_field: bad.append("FIELD "+g(a,"field"))
    if r["geo_title"]!=r["source_name"]: bad.append("TITLE")
    if r["sample_name"][0]!=r["geo_title"][0].replace("M","M") : pass
    if r["ena_sample_title"] and r["ena_sample_title"]!=r["geo_title"]: bad.append("ENA:"+r["ena_sample_title"]+"/"+r["ena_sample_alias"])
    sexletter=r["geo_title"][0]
    if sexletter!=r["Factor Value[Sex]"][0]: bad.append("NAMESEX")
    k=(r["Factor Value[Sex]"],ir,r["Factor Value[Diet]"],r["Factor Value[Age at Sample Collection]"],g(a,"dose"))
    cnt[k]=cnt.get(k,0)+1
    if bad: print(i,r["sample_name"],r["geo_title"],bad)
for k,v in sorted(cnt.items()): print(v,k)
