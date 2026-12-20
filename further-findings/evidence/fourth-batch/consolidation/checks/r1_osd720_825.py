# Reconciliation: OSD-720 and OSD-825 sample-to-run mapping, computed from NASA's run sheets and the ENA read-run table
# (PRJNA1135248, fetched by the second checker; sample_alias = GSM). Read-only on all inputs.
import csv,re
R=''
ena=list(csv.DictReader(open(R+'downloads/ena.tsv'),delimiter='\t'))
by_gsm={r['sample_alias']:r for r in ena}
by_srs={r['secondary_sample_accession']:r for r in ena}
print('ENA rows',len(ena),'distinct GSM',len(by_gsm),'distinct SRS',len(by_srs))
def load(o,f):
    rows=list(csv.DictReader(open(R+f'data/OSD-{o}/{f}')))
    for r in rows: r['srs']=re.search(r'(SRS\d+)',r['read1_path']).group(1)
    return rows
rs={720:load(720,'GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv'),825:load(825,'GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv')}
grp={}
for o,rows in rs.items():
    for r in rows:
        if o==720: g='|'.join([r['Factor Value[Sex]'],r['Factor Value[Ionizing Radiation]'],r['Factor Value[Time of Sample Collection After Treatment]']])
        else: g='|'.join([r['Factor Value[Sex]'],r['Factor Value[Age]'],r['Factor Value[Diet]']])
        grp[(o,r['Sample Name'])]=g
bad={}
for o,rows in rs.items():
    print('\nOSD',o,'rows',len(rows))
    out=[]
    for r in rows:
        g=r['Sample Name']
        arch=by_gsm[g]['secondary_sample_accession']
        owner=by_srs[r['srs']]['sample_alias']
        if arch!=r['srs']:
            ot=by_srs[r['srs']]['sample_title']
            og=grp.get((o,owner)) or ('in OSD-'+('825' if o==720 else '720')+': '+str(grp.get((825 if o==720 else 720,owner))) if grp.get((825 if o==720 else 720,owner)) else 'not in OSD-720 or 825')
            out.append((g,r['Source Name'],grp[(o,g)],r['srs'],arch,owner,ot,og))
    for x in out: print(' | '.join(x))
    print('rows wrong',len(out),'of',len(rows))
    bad[o]={x[0] for x in out}
    # read depth check from run sheet is not available; ENA read counts used elsewhere
print('\nGSM wrong in both studies',sorted(bad[720]&bad[825]))
print('GSM in both run sheets',len({r['Sample Name'] for r in rs[720]}&{r['Sample Name'] for r in rs[825]}))
print('distinct GSM wrong overall',len(bad[720]|bad[825]))
# which of the two studies' wrong rows have an owner that is not in the same study
for o in (720,825):
    names={r['Sample Name'] for r in rs[o]}
    for g in sorted(bad[o]):
        r=[x for x in rs[o] if x['Sample Name']==g][0]
        owner=by_srs[r['srs']]['sample_alias']
        if owner not in names: print('OSD',o,g,'holds run of',owner,by_srs[r['srs']]['sample_title'],'(not in this study)')
