import csv,re,sys
L="label-reading/tables/"
r=list(csv.reader(open(L+sys.argv[1]+".csv",newline='')));h=r[0]
ix=lambda c:[j for j,x in enumerate(h) if x.startswith(c)][0]
def g(row,c):
    try: return " ".join(row[ix(c)].split())
    except IndexError: return ""
for i,row in enumerate(r[1:],1):
    nf=[ (x.split("[")[1][:6]+"="+g(row,x)[:14]) for x in h if x.startswith("Factor Value") ]
    ch=g(row,"geo_characteristics")
    ch=re.sub(r"strain: [^|]*\| Sex: \w+ \| ","",ch)
    ch=ch.replace("tissue: ","")
    print(i,g(row,"source_name")[:14],"|"," ".join(nf),"|",g(row,"geo_title")[:30],"|",ch[:80],"|",g(row,"geo_description")[:60])
