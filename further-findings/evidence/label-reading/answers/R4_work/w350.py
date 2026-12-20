import csv,re
D="label-reading/"
r=list(csv.reader(open(D+"tables/OSD-350.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if c in x][0]
out=csv.writer(open(D+"answers/R4.csv","a",newline=''))
rows=[]
for i,row in enumerate(r[1:],1):
    s=row[ix("sample_name")];a=row[ix("biosample_attributes")];b=row[ix("biosample_accession")]
    st=re.search(r"strain: ([^|]+?) \|",a).group(1).strip()
    if st.replace("_","-")!=s: rows.append((i,s,st,b))
out.writerow(["OSD-350","27 rows (listed in the per-row findings)","(BioSample accessions as listed by NASA)","strain / individual isolate","NASA strain follows its sample name, e.g. IIF6SW-F2","archive strain at the same BioSample, e.g. IF2SG-B2","biosample_attributes (strain)","pattern","27 of 30","sure","The set of 30 strain names is the same on both sides (only 3 rows match: F3-1F3-F, IF2SW-F5, IIF7SW-F2) so NASA's strain labels and the archive BioSample records are permuted against each other. Rows 4, 5 and 12 are also given a SpaceX / 2015-11-20 collection in the archive (NASA calls all samples Space Flight with ISS-derived names). Examples: row 2 F3-4F1-F against F3_4F2_F, row 3 F3-4F2-F against F3_4F1_F (swapped pair)."])
for i,s,st,b in rows:
    out.writerow(["OSD-350",s,b,"strain","Strain: "+s,"strain: "+st,"biosample_attributes","contradiction","27 of 30","sure","row %d of the table; part of the whole-study permutation of strain names"%i])
