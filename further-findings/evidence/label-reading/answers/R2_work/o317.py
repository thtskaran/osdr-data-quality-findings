import csv,re
csv.field_size_limit(10**9)
for i,r in enumerate(csv.DictReader(open("label-reading/tables/OSD-317.csv",newline="")),1):
    a=r["geo_characteristics"]
    g=lambda k:(re.search(k+r": ([^|]*)",a) or [None,""])[1].strip()
    print(i,r["sample_name"],r["source_name"][-7:],"|N:",r["Factor Value[Absorbed Radiation Dose]"],r["Factor Value[Time of Sample Collection After Treatment]"],r["Factor Value[Ionizing Radiation]"],"|A:",g("radiation type"),g(r"dose \(gy\)"),g(r"time \(days\)"),"|",r["geo_title"], "|",re.sub(r"\s+"," ",r["geo_description"])[:30], "|", r["nasa_comments"][:40])
