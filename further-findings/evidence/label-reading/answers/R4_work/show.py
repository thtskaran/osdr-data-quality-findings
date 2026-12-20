import csv,sys
L="label-reading/tables/"
s=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
W=int(sys.argv[4]) if len(sys.argv)>4 else 600
if a==0: print(open(L+s+".txt").read())
r=list(csv.reader(open(L+s+".csv",newline='')))
h=r[0]; rows=r[1:]
n=lambda c:" ".join(c.split())
skip={'nasa_archive_accessions','geo_accession','biosample_found_via','ena_organism','biosample_organism','geo_organism','study','nasa_sample_file','archive_records_found','nasa_accessions_without_record','biosample_admin_fields'}
var=[]
for j,c in enumerate(h):
    if c in skip: continue
    vals={n(x[j]) for x in rows}
    if vals=={''}: continue
    if len(vals)==1:
        if a==0: print("CONST",c,"=",list(vals)[0][:W])
    else: var.append(j)
if a==0: print("N rows",len(rows))
for i,row in enumerate(rows,1):
    if a<=i<=b:
        bs=any(n(row[k]) for k,c in enumerate(h) if c=="biosample_title")
        gs=any(n(row[k]) for k,c in enumerate(h) if c=="geo_title")
        print(i,"|".join(h[j].replace("Characteristics","Ch").replace("Factor Value","FV")[:22]+"="+n(row[j])[:(70 if h[j]=="nasa_parameters" else 140 if h[j]=="nasa_comments" else W)] for j in var if n(row[j]) and not (h[j].startswith("ena_") and (bs or gs)) and h[j] not in ("biosample_accession","biosample_sample_name") and not (h[j]=="nasa_comments" and False)))
