# OSD-280: NASA Time factor against the BioSample flight_time_ref / collection_point, all 91 samples.
import csv,re,collections
rows=list(csv.DictReader(open('label-reading/tables/OSD-280.csv')))
c=collections.Counter(); r14=[]
for r in rows:
    a=r['biosample_attributes']; g=lambda k:(re.search(k+r': ([^|]*)',a) or [None,''])[1].strip()
    ref=g('flight_time_ref'); c[(r['Factor Value[Time]'],('L-' if ref.startswith('L-') else ref if ref.startswith('R-14') else 'R-other' if ref.startswith('R-') else ref[:2]),g('collection_point'))]+=1
    if ref=='R-14': r14.append((r['sample_name'],r['Factor Value[Time]'],g('subject'),re.search(r'(SAMN\d+)',r['nasa_archive_accessions']).group(1),g('collection_point'),g('geo_loc_name')))
for k,v in sorted(c.items(),key=str): print(k,v)
print('R-14 samples:'); [print(x) for x in r14]
print('NASA pre-flight total',sum(v for k,v in c.items() if k[0]=='pre-flight'),'during flight total',sum(v for k,v in c.items() if k[0]=='during flight'))
