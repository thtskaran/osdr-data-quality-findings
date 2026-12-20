import csv,json,glob,collections,re
R=''
X=R+'downloads/'
s=list(csv.reader(open(R+'data/OSD-280/OSD-280_metadata_OSD-280-ISA/s_OSD-280.txt'),delimiter='\t'))
a=list(csv.reader(open(R+'data/OSD-280/OSD-280_metadata_OSD-280-ISA/a_OSD-280_amplicon-sequencing_16s_Illumina.txt'),delimiter='\t'))
sh=s[0]; ah=a[0]
srr2bs={r[0]:r[2] for r in a[1:]}
ena={d['run_accession']:d for d in csv.DictReader(open(X+'f2_ena.tsv'),delimiter='\t')}
def ch(bs,k):
    try: return bs['characteristics'][k][0]['text']
    except KeyError: return ''
rows=[]
for r in s[1:]:
    d=dict(zip(sh,r)); run=d['Sample Name']
    sm=srr2bs[run]; f=X+'f2_bs/'+sm+'.json'
    try: b=json.load(open(f))
    except Exception: b=None
    o=dict(run=run,nasa_biosample=sm,nasa_source=d['Source Name'],nasa_time_factor=d['Factor Value[Time]'],nasa_timepoint=d['Parameter Value[Sample Collection Timepoint]'],nasa_subject=d['Parameter Value[Subject ID]'])
    e=ena.get(run); o['ena_biosample']=e['sample_accession'] if e else ''
    if b:
        o.update(bs_name=b['name'],bs_collection_point=ch(b,'collection point'),bs_flight_time_ref=ch(b,'flight_time_ref'),bs_subject=ch(b,'subject'),bs_geo=ch(b,'geo loc name'),bs_latlon=ch(b,'lat lon'),bs_shed=ch(b,'viral_shedding'))
    rows.append(o)
w=csv.DictWriter(open(R+'label-second-check-x9/checks/F2_rows.csv','w'),fieldnames=sorted({k for o in rows for k in o}));w.writeheader();w.writerows(rows)
print(len(rows),'rows; with BioSample',sum('bs_name' in o for o in rows))
print('biosample same in ENA and NASA assay:',sum(o['nasa_biosample']==o['ena_biosample'] for o in rows if o['ena_biosample']))
c=collections.Counter((o['nasa_time_factor'],o.get('bs_collection_point')) for o in rows); print(c)
c=collections.Counter((o['nasa_source'],o.get('bs_flight_time_ref')) for o in rows if o.get('bs_flight_time_ref')!=o['nasa_source']); print('source vs flight_time_ref mismatches',c)
c=collections.Counter((o['nasa_subject'],o.get('bs_subject')) for o in rows); print('subject',c)
c=collections.Counter((o.get('bs_collection_point'),o.get('bs_geo'),o.get('bs_latlon')) for o in rows); print(c)
