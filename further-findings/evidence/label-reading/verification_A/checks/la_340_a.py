import csv
r=list(csv.DictReader(open("label-reading/tables/OSD-340.csv")))
n=0
for i,x in enumerate(r):
    a=x['sample_name']; b=x['biosample_sample_name']
    # name format: id - tag - group
    ga=a.split(' - ',2)[-1]; gb=b.split(' - ',2)[-1]
    sa=x['Characteristics[Sex]'].lower(); sb=[t for t in x['biosample_attributes'].split(' | ') if t.startswith('sex')][0].split(': ')[1]
    print(i,x['nasa_archive_accessions'][:10],'|',a,'|',b,'|',sa,sb,'| samegroup' if ga==gb else '| DIFFGROUP', x['ena_library_name'], 'SAME' if a==b else 'shift')
