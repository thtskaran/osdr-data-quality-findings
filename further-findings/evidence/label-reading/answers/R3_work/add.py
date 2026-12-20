import csv,sys
A="label-reading/answers/"
f,=sys.argv[1:]  # 'R3' or 'R3_studies'
with open(A+f+".csv","a",newline="") as o:
    w=csv.writer(o)
    for line in sys.stdin:
        line=line.rstrip("\n")
        if line: w.writerow(line.split("\t"))
