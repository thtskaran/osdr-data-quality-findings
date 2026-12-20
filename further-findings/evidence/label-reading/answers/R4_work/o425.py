import csv,re
L="label-reading/tables/"
r=list(csv.reader(open(L+"OSD-425.csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
for i,row in enumerate(r[1:],1):
    g=row[ix("Factor Value[Genotype")];gen=row[ix("Factor Value[Generation")][:3];ag=row[ix("Factor Value[Altered")]
    ex=row[ix("Characteristics[Experiment")][-1]; st=row[ix("Characteristics[Strain")]
    sn=row[ix("geo_source_name")].replace("\xb5","u");ti=row[ix("geo_title")].replace("\xce\xbc","u").replace("μ","u")
    gc=row[ix("geo_characteristics")]
    gk={"Wild Type":"N2","hda-4 (ok518) mutant":"hda-4","sir-2.1 (ok434) mutant":"sir-2.1"}[g]
    bad=[]
    if gk not in sn: bad.append("geno")
    if gen not in sn: bad.append("gen")
    if ("uG" if "flight" in sn else "1G")!=("uG" if ag=="uG" else "1G"): bad.append("grav")
    if "1G" in ag and "flight" in sn: bad.append("grav2")
    rep=re.search(r"replicate (\d)",sn).group(1)
    if rep!=ex: bad.append("rep!=exp "+rep+ex)
    if bad or i<3: print(i,g,gen,ag,"Exp"+ex,"|",row[ix("source_name")],"|",sn,"|",gc[:60],bad)
