import csv,re
csv.field_size_limit(10**9)
for i,r in enumerate(csv.DictReader(open("label-reading/tables/OSD-303.csv",newline="")),1):
    a=r["biosample_attributes"]
    st=re.search(r"strain: ([^|]*)",a); loc=re.search(r"geo_loc_name: ([^|]*)",a); cd=re.search(r"collection_date: ([^|]*)",a)
    print(i,r["sample_name"],"|",r["Characteristics[Organism]"],"|",r["Factor Value[Strain]"],"|",r["source_name"][-12:],"| BS:",r["biosample_title"][-45:],"|",r["biosample_sample_name"],"|",st and st.group(1),"|",loc and loc.group(1),"|",cd and cd.group(1),"| ena:",r["ena_sample_title"][:30],r["ena_sample_alias"][:18],"|",r["nasa_parameters"][-40:], "|", r["Characteristics[Strain]"])
