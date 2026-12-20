import csv,sys,re
L="label-reading/tables/"
s=sys.argv[1]; a=int(sys.argv[2]); b=int(sys.argv[3]); cols=sys.argv[4].split(","); W=int(sys.argv[5]) if len(sys.argv)>5 else 80
r=list(csv.reader(open(L+s+".csv",newline='')))
h=r[0]
n=lambda c:" ".join(c.split())
idx=[]
for c in cols:
    m=[j for j,x in enumerate(h) if x.startswith(c) or c in x]
    idx+=m[:1]
for i,row in enumerate(r[1:],1):
    if a<=i<=b: print(i,"|".join(n(row[j])[:W] for j in idx))
