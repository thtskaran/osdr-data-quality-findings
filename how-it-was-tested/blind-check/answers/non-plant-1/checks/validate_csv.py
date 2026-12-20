import csv
r=list(csv.reader(open('blind-check/answers/non-plant-1/answers_NP1.csv',newline='')))
print(len(r)-1,'rows; columns per row:',sorted({len(x) for x in r}))
for x in r[1:]:
    print(x[0],x[1],'tier='+x[5],x[6])
