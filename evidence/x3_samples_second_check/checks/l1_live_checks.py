# Live service (fetched 2026-12-18 ~13:10-13:15 UTC) vs the local 17-Dec copy
import json, datetime, glob, csv
L='external/verification/x3_samples_second_check/live/'
def sample_table(meta,osd):
    s=meta['study'][f'OSD-{osd}']['additionalInformation']['samples']
    out=[]
    for k,v in s.items():
        hd={h['field']:h['title'] for h in v['header']}
        for r in v['raw']: out.append({hd.get(f,f):r[f] for f in r})
    return out
for osd,names in [(217,['Atha_Ws_root_FLT_Rep1','Atha_Ws_leaf_GC_Rep1','GSM2517005']),(416,['GSM3330770']),(44,['Atha_Col-0_wo_WT_GC_Rep1'])]:
    m=json.load(open(L+f'meta{osd}.json')); st=sample_table(m,osd)
    print('\nOSD',osd,'live sample rows',len(st))
    for r in st:
        nm=r.get('Sample Name')
        if nm in names: print('  ',nm,{k:v for k,v in r.items() if k in('Source Name','Factor Value[Organism Part]','Factor Value[Spaceflight]','Characteristics[organism part]','Comment[Sample name notes]','Characteristics[Material Type]','Comment[Original Submitted Sample Name]')})
# assay table for 44 (extract names) live
m=json.load(open(L+'meta44.json')); a=m['study']['OSD-44']['additionalInformation']['assays']
for k,v in a.items():
    hd={h['field']:h['title'] for h in v['header']}
    r=v['raw'][0]; print('\nOSD-44 live assay',k,'row0:',{hd[f]:r[f] for f in r if hd.get(f) in('Sample Name','Extract Name','Labeled Extract Name','Hybridization Assay Name','Scan Name','Array Data File')})
# file lists
def files(osd):
    d=json.load(open(L+f'files{osd}.json')); 
    ff=d['studies'][f'OSD-{osd}']['study_files'] if 'studies' in d else d
    return ff
for osd in (217,416,44,418,246,588,758,759,514,577):
    ff=files(osd)
    print('\nOSD',osd,'live files',len(ff))
    if osd in(44,418,246,217):
        for f in ff:
            n=f['file_name']
            if osd==44 and not n.endswith('.zip') or osd==418 and ('571576' in n or '571577' in n) and 'raw' in n and n.endswith('.gz') or osd==246 and 'rRNArm' in n and ('differential' in n or 'Normalized' in n) or osd==217 and n.endswith(('.zip',)):
                print('   ',n[:80],f.get('file_size'),datetime.datetime.fromtimestamp(f['date_updated'],datetime.UTC).strftime('%Y-%m-%d'))
    if osd in (588,758,759,514,577):
        names=[f['file_name'] for f in ff]
        old=[n for n in names if '-seq_' in n and any(k in n for k in('SampleTable','differential','contrasts','Normalized','Unnormalized'))]
        print('    legacy-named table files still listed:',len(old),old[:4])
