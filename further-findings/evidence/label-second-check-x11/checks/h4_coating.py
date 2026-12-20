import csv
r=list(csv.reader(open('data/OSD-936/OSD-936_metadata_OSD-936-ISA/s_OSD-936.txt'),delimiter='\t')); h=r[0]
ci=[i for i,x in enumerate(h) if 'Factor Value' in x]
print([h[i] for i in ci])
for row in r[1:]:
    print(row[h.index('Sample Name')],[row[i] for i in ci])
