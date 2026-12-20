import csv,sys
L="label-reading/tables/"
rows=list(csv.reader(open(L+sys.argv[1]+".csv",newline="")))
h=rows[0]
for i in sys.argv[2:]:
    r=rows[int(i)]
    print(i,{h[j]:r[j] for j in range(len(h)) if r[j]})
