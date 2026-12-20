# Reconciliation facts read from NASA's local copy (17 Dec 2026) and from the checks' saved tables.
# Reads only; no outside requests. Output: l2_reconcile.out
import csv, glob, os, re, collections
ROOT = '.'
V = ROOT + '/'
def tsv(path):
    with open(path, newline='', encoding='utf-8', errors='replace') as f:
        return list(csv.reader(f, delimiter='\t'))
def isa(osd, prefix):
    p = glob.glob(f'{ROOT}/data/OSD-{osd}/*ISA*/{prefix}_*.txt')
    return p[0]
def col(h, key, nth=0):
    c = [i for i, x in enumerate(h) if key.lower() in x.lower()]
    return c[nth] if len(c) > nth else None

print('=== OSD-14: gravity factor as NASA has it, sample table and groups')
s = tsv(isa(14, 's')); h = s[0]
ci = {k: col(h, k) for k in ('Sample Name', 'Source Name', 'Factor Value')}
for r in s[1:]:
    print(r[ci['Sample Name']], '|', [x for i, x in enumerate(r) if 'Factor Value' in h[i]])
print(open(glob.glob(f'{ROOT}/data/OSD-14/GLDS-14_array_SampleTable*.csv')[0]).read())
s15 = tsv(isa(15, 's')); h15 = s15[0]
print('--- OSD-15 sample table rows naming RWV-V / GSM42483x')
for r in s15[1:]:
    t = '\t'.join(r)
    if 'RWV-V' in t or 'GSM424832' in t or 'GSM424833' in t:
        print(r[col(h15, 'Sample Name')], '|', [x for i, x in enumerate(r) if 'Factor Value' in h15[i]])

print('\n=== OSD-178: GSM526647 and the 4 h groups in NASA SampleTable')
st = list(csv.reader(open(glob.glob(f'{ROOT}/data/OSD-178/GLDS-178_array_SampleTable*.csv')[0])))
g4 = collections.defaultdict(list)
for r in st[1:]:
    if '4 hour' in r[1] and 'He-4' in r[1]: g4[r[1]].append(r[0])
for k, v in g4.items(): print(k, len(v), v)
s = tsv(isa(178, 's')); h = s[0]
for r in s[1:]:
    if 'GSM526647' in '\t'.join(r):
        print([x for i, x in enumerate(r) if 'Factor Value' in h[i] or 'Sample Name' in h[i]][:8])
print('\n=== OSD-280: R-14 rows and free-text timepoints')
s = tsv(isa(280, 's')); h = s[0]
iT = col(h, 'Factor Value[Time'); iS = col(h, 'Source Name'); iN = col(h, 'Sample Name')
iP = [i for i, x in enumerate(h) if 'Collection Timepoint' in x]
print('Time factor column:', h[iT], '| timepoint columns:', [h[i] for i in iP])
for r in s[1:]:
    if r[iS].strip() == 'R-14':
        print('R-14:', r[iN], '|', r[iT], '|', [r[i] for i in iP])
print('Time factor counts:', dict(collections.Counter(r[iT] for r in s[1:])), 'n=', len(s) - 1)
for r in s[1:]:
    if any('180' in r[i] for i in iP):
        print('free text 180:', r[iN], r[iS], '|', r[iT], '|', [r[i] for i in iP])
a = tsv(glob.glob(f'{ROOT}/data/OSD-280/*ISA*/a_*.txt')[0]); ha = a[0]
iR = [i for i, x in enumerate(ha) if 'Raw Data File' in x or 'Run' in x]
print('assay raw/run columns:', [ha[i] for i in iR][:6])
srr = {}
for r in a[1:]:
    for i in range(len(r)):
        m = re.findall(r'SRR\d+', r[i])
        if m: srr[r[col(ha, 'Sample Name')]] = m[0]; break
want = ['SRR8985925', 'SRR8985945', 'SRR8985898', 'SRR8985910', 'SRR8985976']
for r in s[1:]:
    if srr.get(r[iN]) in want or any(w in '\t'.join(r) for w in want):
        print('row for', [w for w in want if w in '\t'.join(r) or srr.get(r[iN]) == w], r[iN], r[iS], r[iT])

print('\n=== OSD-350: check table (lb_350_correction_table.csv) and local NASA copy')
t = list(csv.DictReader(open(V + 'label-reading/verification_B/checks/lb_350_correction_table.csv')))
print('rows', len(t), collections.Counter(r['status'] for r in t), 'species mismatch rows', sum(1 for r in t if r['species_mismatch_today']))
s = tsv(isa(350, 's')); h = s[0]; iN = col(h, 'Sample Name')
iB = col(h, 'BioSample') if col(h, 'BioSample') is not None else None
a = tsv(glob.glob(f'{ROOT}/data/OSD-350/*ISA*/a_*.txt')[0]); ha = a[0]
nasa_srr = {}
for r in a[1:]:
    ms = [m for x in r for m in re.findall(r'SRR\d+', x)]
    nasa_srr[r[col(ha, 'Sample Name')]] = ms[0] if ms else None
agree = sum(1 for r in t if nasa_srr.get(r['nasa_sample_name']) == r['SRR_nasa_lists_today'])
print('table SRR equals local NASA assay SRR for', agree, 'of', len(t))
for r in t:
    print(r['nasa_sample_name'], '|', r['nasa_organism_for_name'], '| NASA SRR', r['SRR_nasa_lists_today'], '-> should be', r['SRR_of_that_SAMN'], '| SAMN', r['SAMN_nasa_lists_today'], '->', r['SAMN_whose_archive_strain_equals_name'], '|', r['status'], '|', r['species_of_that_assembly'] if r['species_mismatch_today'] else '')

print('\n=== OSD-340: F7_rows.csv (second check) against local NASA copy')
rows = list(csv.DictReader(open(V + 'label-second-check-x9/checks/F7_rows.csv')))
print('rows', len(rows), 'different animal', sum(1 for r in rows if r['same_animal'] != 'True'), 'sex differs', sum(1 for r in rows if r['same_animal'] != 'True' and r['other_sex'] != r['nasa_sex']))
s = tsv(isa(340, 's')); h = s[0]
print('factor columns:', [x for x in h if 'Factor Value' in x], '| sex column:', [x for x in h if 'Sex' in x])
print('different-sex rows:', [(r['nasa_sample'], r['run'], r['nasa_sex'], r['other_sex']) for r in rows if r['same_animal'] != 'True' and r['other_sex'] != r['nasa_sex']])
print('wrong rows:', [(r['nasa_sample'], r['run'], r['ena_alias']) for r in rows if r['same_animal'] != 'True'])

print('\n=== OSD-301: Treatment factor by sample name')
s = tsv(isa(301, 's')); h = s[0]; iN = col(h, 'Sample Name'); iT = col(h, 'Factor Value[Treatment')
print(collections.Counter(('noCAAT' if 'noCAAT' in r[iN] else 'CAAT', r[iT]) for r in s[1:]))
print('organism field:', collections.Counter(r[col(h, 'Organism')] for r in s[1:]))

print('\n=== OSD-565: Treatment 1 root group, GSM6604853 comment, DE counts')
st = list(csv.reader(open(f'{ROOT}/data/OSD-565/GLDS-558_rna_seq_SampleTable.csv')))
g = collections.defaultdict(list)
for r in st[1:]: g[r[1]].append(r[0])
for k, v in g.items():
    if 'Roots' in k: print(k, len(v), v if len(v) > 3 else '')
s = tsv(isa(565, 's')); h = s[0]
for r in s[1:]:
    if 'GSM6604853' in '\t'.join(r):
        print('GSM6604853 row:', [(h[i], x) for i, x in enumerate(r) if 'Comment[Other Sample' in h[i] or h[i] == 'Source Name' or 'Factor Value[Treatment' in h[i]])
de = csv.reader(open(f'{ROOT}/data/OSD-565/GLDS-558_rna_seq_differential_expression.csv'))
hd = next(de)
padj = [i for i, x in enumerate(hd) if x.lower().startswith('adj.p.value') and 'Roots' in x and 'Treatment 1' in x.replace('.', ' ')]
print('adj-p columns involving root Treatment 1 (as written):', len(padj))
cnts = [0] * len(padj)
for r in de:
    for j, i in enumerate(padj):
        try:
            if float(r[i]) < 0.05: cnts[j] += 1
        except: pass
for i, c in zip(padj, cnts): print(c, hd[i][:150])

print('\n=== OSD-255: what GEO says about the accession NASA lists (from label-reading/tables/OSD-255.csv)')
t = list(csv.DictReader(open(V + 'label-reading/tables/OSD-255.csv')))
print(len(t), 'rows; columns', [c for c in t[0].keys() if c.startswith('geo_')])
for r in t[:3] + t[-1:]:
    print(r['sample_name'], r['source_name'], '|', r.get('nasa_archive_accessions', '')[:60], '|', r.get('geo_title', ''), '|', r.get('geo_organism', ''))
