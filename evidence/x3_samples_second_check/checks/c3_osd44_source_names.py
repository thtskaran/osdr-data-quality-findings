# (inline script used to produce c3_osd44_source_names.out)
import csv
ae={}
rows=list(csv.reader(open('external/verification/x3_samples_second_check/x44/sdrf.txt'),delimiter='\t')); h=rows[0]
for r in rows[1:]: ae[r[h.index('Array Data File')]]=(r[0],r[h.index('Factor Value[genotype]')],r[h.index('Factor Value[growth condition]')])
n=list(csv.DictReader(open('data/OSD-44/GLDS-44_array_microarray_v0_runsheet.csv')))
for x in n:
    cel=x['Array Data File Name'].replace('GLDS-44_microarray_','')
    print(cel,ae[cel],x['Source Name'],x['Factor Value[Genotype]'],x['Factor Value[Spaceflight]'])
