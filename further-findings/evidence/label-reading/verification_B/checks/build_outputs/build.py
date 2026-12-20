import sys,csv,re,collections
sys.path.insert(0,'checks/build_outputs')
from claims_b import CL
R='label-reading/'
OUT=R+'verification_B/'
# reader rows -> claim mapping
rd=[]
for n in ('R3','R4'):
    for r in csv.DictReader(open(R+f'answers/{n}.csv')): r['reader']=n; rd.append(r)
def claim_of(r):
    s=r['study'];a=r['attribute'].lower();k=r['kind']
    if s=='OSD-86': return 'LB01'
    if s=='OSD-280': return 'LB02'
    if s=='OSD-72': return 'LB03' if a=='strain' else 'LB04'
    if s=='OSD-178': return 'LB05' if 'distance' in a else 'LB06'
    if s=='OSD-350': return 'LB07'
    if s=='OSD-901': return 'LB09' if a=='genotype' else 'LB08'
    if s=='OSD-936': return 'LB10'
    if s=='OSD-279': return 'LB11'
    if s=='OSD-916': return 'LB12'
    if s=='OSD-794': return 'LB13'
    if s=='OSD-129': return 'LB14'
    if s=='OSD-114': return 'LB15'
    if s=='OSD-367': return 'LB16'
    if s=='OSD-432': return 'LB17'
    if s=='OSD-73': return 'LB18'
    if s=='OSD-304': return 'LB19'
    if s=='OSD-29': return 'LB20' if 'accession' in a else 'LB23'
    if s=='OSD-455': return 'LB22' if 'ionizing' in a else 'LB21'
    if s=='OSD-311': return 'LB24'
    if s=='OSD-302': return 'LB25'
    if s=='OSD-295': return 'LB26'
    if s=='OSD-192': return 'LB28' if a=='individual' else 'LB27'
    if s=='OSD-294': return 'LB29'
    if s=='OSD-258': return 'LB30'
    if s=='OSD-51': return 'LB31'
    if s=='OSD-26': return 'LB32'
    if s=='OSD-30': return 'LB33'
    if s=='OSD-40': return 'LB34'
    if s=='OSD-111': return 'LB35'
    if s=='OSD-342': return 'LB36'
    if s=='OSD-999': return 'LB37'
    if s=='OSD-133': return 'LB38'
    if s=='OSD-305': return 'LB39'
    if s=='OSD-356': return 'LB40'
    if s=='OSD-497': return 'LB41'
    raise Exception(s+a)
by=collections.defaultdict(list)
for r in rd: by[claim_of(r)].append(r)
rank={'sure':0,'probable':1,'guess':2}
# order: sure studies first, then probable, then guess (best confidence among the claim's rows)
ids=sorted(CL, key=lambda i:(min(rank[r['confidence']] for r in by[i]), int(i[2:])))
assert set(by)==set(CL), set(CL)^set(by)
with open(OUT+'register.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','study','flag_as_the_reader_gave_it','reader','reader_confidence','reader_rows','rows_in_reader_file_for_this_claim'])
    for i in ids:
        rs=by[i]; r0=rs[0]
        flag=f"{r0['attribute']}: NASA '{r0['nasa_value'][:90]}' against archive '{r0['archive_value'][:110]}' ({r0['kind']}, scope {r0['scope']}). Note: {r0['note'][:220]}"
        w.writerow([i,CL[i]['study'],flag,'/'.join(sorted({r['reader'] for r in rs})),'/'.join(sorted({r['confidence'] for r in rs},key=lambda x:rank[x])),'; '.join(sorted({r['nasa_sample_name'][:40] for r in rs}))[:200],len(rs)])
with open(OUT+'verdicts.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['id','study','verdict','tier','new_or_known','rows_affected','who_is_wrong','one_line','claim_file'])
    for i in ids:
        c=CL[i]; wrong=re.search(r'## Who is wrong\n(.*?)\n\n',c['text'],re.S)
        w.writerow([i,c['study'],c['verdict'],c['tier'],c['status'],c['rows'],(wrong.group(1) if wrong else '')[:160].replace('\n',' '),c['title'],f'claims/{i}.md'])
for i in ids:
    c=CL[i]
    hdr=f"# {i}: {c['study']}: {c['title']}\n\nReader: {', '.join(sorted({r['reader'] for r in by[i]}))}. Flag as given: see register.csv. Date of checks: 19 December 2026. Live service checked 19 Dec 2026 (metadata JSON, file list and ISA zip; `checks/live_isa_diff.out`): no study in this set differs from the local copy of 17 Dec 2026 beyond line endings, so nothing is ALREADY CORRECTED.\n\n**Verdict: {c['verdict']}. Tier: {c['tier']}. Status: {c['status']}. Rows: {c['rows']}.**\n"
    open(OUT+f'claims/{i}.md','w').write(hdr+c['text'])
print(len(ids),'claims'); 
print([ (i,len(by[i])) for i in ids])
import json; json.dump(ids,open('checks/build_outputs/ids.json','w'))
