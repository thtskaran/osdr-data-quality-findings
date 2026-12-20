# OSD-916: Spaceflight and Euthanasia Location by archive experiment group.
import csv,collections,re
rows=list(csv.DictReader(open('label-reading/tables/OSD-916.csv')))
c=collections.Counter()
for r in rows:
    g=re.search(r'experiment group: ([^|]*)',r['geo_characteristics']).group(1).strip()
    c[(g,r['Factor Value[Spaceflight]'],r['Factor Value[Euthanasia Location]'])]+=1
for k,v in sorted(c.items()): print(k,v)
