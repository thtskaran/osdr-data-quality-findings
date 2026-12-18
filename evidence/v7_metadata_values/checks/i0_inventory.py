"""V7-I step 0: pair every DE table with (SampleTable, normalised expression file) in the same study folder; validate a python make.names emulation
against the 1514 raw->processed pairs seen in contrasts files (positive control for group mapping)."""
import csv, glob, os, re, json, collections
ROOT='<project>'
D=ROOT+'/research_notes/NASA record verification/v7_metadata_values/checks/'
def make_names(s):
    s=re.sub(r'[^\w.]','.',s,flags=re.U)
    s=s.replace('_','_')
    return s
# validate vs the real pairs
ok=bad=0; badl=[]
for r in csv.DictReader(open(ROOT+'/research_notes/NASA record verification/v7_metadata_values/name_damage.csv')):
    if make_names(r['raw'])==r['processed']: ok+=1
    else: bad+=1; badl.append((r['raw'],r['processed'],make_names(r['raw'])))
print('make.names emulation on changed groups: ok',ok,'bad',bad); print(badl[:5])
pairs=[]
for f in sorted(glob.glob(ROOT+'/data/OSD-*/*differential_expression*.csv')):
    d=os.path.dirname(f); osd=d.split('/')[-1]; b=os.path.basename(f)
    st=os.path.getsize(f)/1e6
    sfx=b.split('differential_expression')[1]
    pre=b.split('differential_expression')[0]
    cand_norm=[pre+'Normalized_Counts'+sfx, pre+'normalized_expression_probeset'+sfx, pre+'normalized_expression'+sfx]
    # variants where the suffix contains GLmicroarray: normalized_expression_probeset_GLmicroarray.csv
    if 'array' in pre:
        base=sfx
        cand_norm=[pre+'normalized_expression_probeset'+base, pre+'normalized_expression'+base]
    norm=[os.path.join(d,c) for c in cand_norm if os.path.exists(os.path.join(d,c))]
    cs=[os.path.join(d,pre+'SampleTable'+sfx)]
    cs=[c for c in cs if os.path.exists(c)]
    pairs.append(dict(study=osd,de=b,size_mb=round(st,1),norm=os.path.basename(norm[0]) if norm else '',sampletable=os.path.basename(cs[0]) if cs else ''))
with open(D+'i0_pairs.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(pairs[0])); w.writeheader(); w.writerows(pairs)
print(len(pairs),'DE files;',sum(1 for p in pairs if p['norm']),'with norm file;',sum(1 for p in pairs if p['sampletable']),'with sampletable;',sum(p['size_mb'] for p in pairs),'MB total')
print([p for p in pairs if not p['sampletable']][:6])
