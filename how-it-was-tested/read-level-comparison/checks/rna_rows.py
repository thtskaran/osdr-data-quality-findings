import sys, csv, json
sys.path.insert(0, 'how-it-was-tested/read-level-comparison/checks')
from readlib import *
B1 = 'downloads/'
ROOT = 'data/'
STUD = {  # osd: (glds prefix, ena project, runsheet, nasa named raw template or trimmed)
 '720': ('GLDS-699', 'PRJNA1135248', 'GLDS-699_rna_seq_bulkRNASeq_v2_runsheet.csv', 'raw'),
 '825': ('GLDS-701', 'PRJNA1135248', 'GLDS-701_rna_seq_bulkRNASeq_v2_runsheet.csv', 'raw'),
 '871': ('GLDS-720', 'PRJNA1081455', 'GLDS-720_rna_seq_bulkRNASeq_v2_runsheet.csv', 'trimmed'),
}
which = sys.argv[1]
glds, proj, rs, kind = STUD[which]
ena = list(csv.DictReader(open(B1 + f'ena_{proj}.tsv'), delimiter='\t'))
by_alias = {r['sample_alias']: r for r in ena}
by_srs = {r['secondary_sample_accession']: r for r in ena}
def ena_url(r, mate):
    u = [x for x in r['fastq_ftp'].split(';') if x.endswith(f'_{mate}.fastq.gz')][0]
    return 'https://' + u
rows = list(csv.DictReader(open(ROOT + f'OSD-{which}/' + rs)))
base = f'https://osdr.nasa.gov/geode-py/ws/studies/OSD-{which}/download?source=datamanager&file='
out = []
aliases = [r['Sample Name'] for r in rows]
for idx, r in enumerate(rows):
    g = r['Sample Name']
    nsrs = r['read1_path'].split('_rna-seq_')[1].split('_R1')[0]
    own = by_alias[g]; claimed = by_srs[nsrs]
    # third: a run of a different sample that is neither own nor claimed, 13 positions on in the table
    j = (idx + 13) % len(rows)
    while by_alias.get(aliases[j]) in (own, claimed): j = (j + 1) % len(rows)
    third = by_alias[aliases[j]]
    disputed = own['run_accession'] != claimed['run_accession']
    fileA = {1: r['read1_path'], 2: r['read2_path']}
    fileB = {m: base + f'{glds}_rna_seq_{g}_GLbulkRNAseq_R{m}_{kind}.fastq.gz' for m in (1, 2)}
    mates = (1, 2) if disputed else (1,)
    for mate in mates:
        for lab, files in (('A_srs_named_raw', fileA), ('B_gsm_named_' + kind, fileB)):
            if lab.startswith('A') and not (disputed or idx % 6 == 0): continue
            try:
                X = head_reads(files[mate])
            except Exception as e:
                out.append(dict(study=which, gsm=g, nasa_file=files[mate].split('file=')[1], mate=mate, filetype=lab, error=repr(e)[:200])); continue
            row = dict(study=which, gsm=g, nasa_file=files[mate].split('file=')[1], mate=mate, filetype=lab, disputed=disputed,
                       own_run=own['run_accession'], claimed_run=claimed['run_accession'], third_run=third['run_accession'],
                       nasa_srs=nsrs, n_nasa_reads=len(X['reads']))
            for nm, rr in (('own', own), ('claimed', claimed), ('third', third)):
                E = head_reads(ena_url(rr, mate))
                c = compare(X['reads'], E['reads']) or {'n': 0}
                row[f'{nm}_n_ena_reads'] = len(E['reads'])
                for k, v in c.items(): row[f'{nm}_{k}'] = round(v, 4) if k != 'n' else v
            out.append(row)
    print(which, g, disputed, flush=True)
keys = []
for o in out:
    for k in o:
        if k not in keys: keys.append(k)
with open(f'how-it-was-tested/read-level-comparison/checks/rna_{which}_rows.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(out)
