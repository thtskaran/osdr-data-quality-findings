import csv, re, collections
D = 'how-it-was-tested/read-level-comparison/'
NRV = ''
def sp(h):
    w = h.split(' ', 1)[1].split() if ' ' in h else []
    return ' '.join(w[:2]).lower()
def norm(s): return ' '.join(s.lower().split()[:2])
claims = {}
for r in csv.DictReader(open(NRV + 'fourth-batch-x8/checks/e7_rows.csv')):
    claims[('391', r['nasa_srr'])] = dict(sample=r['isolate'], nasa_org=r['nasa_organism'], arch_run_sp=r['archive_species_of_srr'], arch_isolate_sp=r['archive_species_of_isolate'])
for r in csv.DictReader(open(NRV + 'label-second-check-x9/checks/F3_rows.csv')):
    claims[('350', r['nasa_run'])] = dict(sample=r['nasa_strain'], nasa_org=r['nasa_species'], arch_run_sp=r['ena_run_species'], arch_isolate_sp=r['asm_species'])
out = []; tab = collections.Counter()
for st in ('350', '391'):
    try: rows = list(csv.DictReader(open(D + f'checks/species_{st}.csv')))
    except FileNotFoundError: continue
    for r in rows:
        c = claims.get((st, r['run']))
        if not c: continue
        reads_sp = sp(r['best_header'])
        same_as_nasa = norm(c['nasa_org']) == reads_sp
        same_as_arch = norm(c['arch_run_sp']) == reads_sp
        claim_other_species = norm(c['nasa_org']) != norm(c['arch_run_sp'])
        out.append(dict(study=st, nasa_sample=c['sample'], run=r['run'], nasa_organism=c['nasa_org'], archive_species_of_run=c['arch_run_sp'], species_from_reads=reads_sp, best_assembly=r['best_gca'], best_containment=r['best_score'], second_best=r['second_score'], n_read_kmers=r['n_read_kmers'],
                        reads_eq_nasa_organism=same_as_nasa, reads_eq_archive_species=same_as_arch, claim_says_other_species=claim_other_species))
        tab[(st, 'claim_other_species' if claim_other_species else 'claim_same_species', 'reads=archive' if same_as_arch else 'reads!=archive', 'reads=NASA' if same_as_nasa else 'reads!=NASA')] += 1
if out:
    with open(D + 'species_rows.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0].keys())); w.writeheader(); w.writerows(out)
for k, v in sorted(tab.items()): print(k, v)
