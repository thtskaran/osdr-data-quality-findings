import sys, csv, re
sys.path.insert(0, 'how-it-was-tested/read-level-comparison/checks')
from readlib import *
B1 = 'downloads/'
NRV = ''
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
which = sys.argv[1]
def load_ena(*ps):
    d = {}
    for p in ps:
        for r in csv.DictReader(open(B1 + f'ena_{p}.tsv'), delimiter='\t'): d[r['run_accession']] = r
    return d
def ena_url(r, mate):
    u = [x for x in r['fastq_ftp'].split(';') if x.endswith(f'_{mate}.fastq.gz')][0]
    return 'https://' + u
rows = []   # (nasa_sample, nasa_attached_run, archive_own_run, ena dict, glds, mates)
if which == '86':
    ena = load_ena('PRJNA274134'); glds = 'GLDS-86_DIP-seq'
    # NASA sample name per run (from NASA's tables, via F1_table): 971,972 controlHm; 973,974 controlMe; 975,976 microgHm; 977,978 microgMe
    nasa = {'SRR1781971': 'controlHm', 'SRR1781972': 'controlHm', 'SRR1781973': 'controlMe', 'SRR1781974': 'controlMe',
            'SRR1781975': 'microgHm', 'SRR1781976': 'microgHm', 'SRR1781977': 'microgMe', 'SRR1781978': 'microgMe'}
    gsmname = {'GSM1598200':'controlHm','GSM1598201':'microgHm','GSM1598202':'controlMe','GSM1598203':'microgMe'}
    arch = {r: gsmname[ena[r]['sample_alias']] for r in nasa}
    for r, s in nasa.items():
        own = [x for x in nasa if arch[x] == s]
        rows.append((s, r, own, ena, 'GLDS-86_DIP-seq', (1, 2), arch[r]))
elif which == '340':
    ena = load_ena('PRJNA487630'); glds = 'GLDS-340_wgs'
    by_alias = {}
    F = list(csv.DictReader(open(NRV + 'label-second-check-x9/checks/F7_rows.csv')))
    for r in F: by_alias[r['ena_alias']] = r['run']
    for r in F:
        own = [by_alias[r['nasa_sample']]] if r['nasa_sample'] in by_alias else []
        rows.append((r['nasa_sample'], r['run'], own, ena, glds, (2,), r['ena_alias']))
elif which == '350':
    ena = load_ena('PRJNA659567', 'PRJNA667181'); glds = 'GLDS-350_wgs'
    byn = {norm(r['sample_alias']): k for k, r in ena.items()}
    for r in csv.DictReader(open(NRV + 'label-second-check-x9/checks/F3_rows.csv')):
        own = [byn[norm(r['nasa_strain'])]] if norm(r['nasa_strain']) in byn else []
        rows.append((r['nasa_strain'], r['nasa_run'], own, ena, glds, (1,), r['ena_run_strain']))
elif which == '391':
    ena = load_ena('PRJNA728748'); glds = 'GLDS-391_wgs'
    for r in csv.DictReader(open(NRV + 'fourth-batch-x8/checks/e7_rows.csv')):
        rows.append((r['isolate'], r['nasa_srr'], [r['archive_srr_of_isolate']], ena, glds, (1,), r['archive_isolate_of_that_srr']))
base = f'https://osdr.nasa.gov/geode-py/ws/studies/OSD-{which}/download?source=datamanager&file='
allruns = [r[1] for r in rows]
out = []
for idx, (ns, att, own, ena, glds, mates, archname) in enumerate(rows):
    third = allruns[(idx + 11) % len(allruns)]
    j = idx + 11
    while third == att or third in own: j += 1; third = allruns[j % len(allruns)]
    own_run = own[0] if own else ''
    # ENA runs file name prefix may differ if run is paired; take mate numbering from ENA
    for mate in mates:
        if att not in ena: out.append(dict(study=which, nasa_sample=ns, error='attached run not in ENA project')); continue
        bad1 = None
        try:
            X = head_reads(base + f'{glds}_{att}_{mate}.fastq.gz')
        except Exception as e:
            bad1 = repr(e)[:200]
            out.append(dict(study=which, nasa_sample=ns, nasa_file=f'{glds}_{att}_{mate}.fastq.gz', mate=mate, nasa_attached_run=att, error=bad1))
            if mate != 1: continue
            mate = 2   # fall back to the other mate when the file is not readable gzip
            try:
                X = head_reads(base + f'{glds}_{att}_{mate}.fastq.gz')
            except Exception as e2:
                out.append(dict(study=which, nasa_sample=ns, nasa_file=f'{glds}_{att}_{mate}.fastq.gz', mate=mate, nasa_attached_run=att, error=repr(e2)[:200])); continue
        row = dict(study=which, nasa_sample=ns, nasa_file=f'{glds}_{att}_{mate}.fastq.gz', mate=mate, nasa_attached_run=att,
                   archive_run_of_that_name=own_run, archive_sample_of_attached_run=archname, third_run=third, n_nasa_reads=len(X['reads']),
                   attached_is_own=(att == own_run))
        for nm, rr in (('attached', att), ('own', own_run), ('third', third)):
            if not rr or rr not in ena: continue
            if rr != att or True:
                E = head_reads(ena_url(ena[rr], mate))
                c = compare(X['reads'], E['reads']) or {'n': 0}
                row[f'{nm}_n_ena_reads'] = len(E['reads'])
                for k, v in c.items(): row[f'{nm}_{k}'] = round(v, 4) if k != 'n' else v
        out.append(row)
    print(which, ns, flush=True)
keys = []
for o in out:
    for k in o:
        if k not in keys: keys.append(k)
with open(f'how-it-was-tested/read-level-comparison/checks/srr_{which}_rows.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(out)
