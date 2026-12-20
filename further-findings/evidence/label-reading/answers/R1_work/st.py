import csv,sys
a=sys.argv[1:]
csv.writer(open("label-reading/answers/R1_studies.csv","a",newline="")).writerow(a)
