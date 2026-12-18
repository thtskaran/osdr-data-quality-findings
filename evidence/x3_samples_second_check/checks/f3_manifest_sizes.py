# Compare sizes of NASA-held raw/processed fastq between study pairs, using the pairing of samples established by identical STAR counts (f2)
import json,pandas as pd,numpy as np,collections
man=collections.defaultdict(dict)
for l in open('manifest/files.jsonl'):
    r=json.loads(l)
    if r['study'] in ('OSD-193','OSD-218','OSD-281','OSD-219'): man[r['study']][r['file_name']]=r
def sizes(s,sample,kind):
    out=[]
    for fn,r in man[f'OSD-{s}'].items():
        if sample in fn and kind in fn and 'trimming' not in fn and 'fastqc' not in fn.lower() and 'multiqc' not in fn.lower() and fn.endswith('.fastq.gz'): out.append((fn,r['file_size']))
    return sorted(out)
def STAR(s): return pd.read_csv(f'data/OSD-{s}/GLDS-{s}_rna_seq_STAR_Unnormalized_Counts_GLbulkRNAseq.csv',index_col=0)
for a,b in [(193,218),(218,281)]:
    A,B=STAR(a),STAR(b); same=[]
    for c in A.columns:
        for d in B.columns:
            if np.array_equal(A[c].values,B[d].values): same.append((c,d))
    print(f'\n{a} vs {b}: {len(same)} identical STAR columns')
    nm=0;tot=0
    for c,d in same:
        sa=sizes(a,c,'raw'); sb=sizes(b,d,'raw')
        eq=[x[1] for x in sa]==[x[1] for x in sb]; tot+=1; nm+=eq
        if tot<=3 or not eq: print(c,d,'raw sizes',[x[1] for x in sa],[x[1] for x in sb],'EQUAL' if eq else 'DIFF')
    print('raw fastq sizes equal for',nm,'of',tot)
