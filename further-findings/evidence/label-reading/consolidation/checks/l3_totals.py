# Totals for the label-reading batch and across batches 2, 3, 4 and the label reading.
import csv, re, collections
V = ''
rows = list(csv.DictReader(open(V + 'label-reading/consolidated.csv', newline='', encoding='utf-8')))
claims = [r for r in rows if r['id'][:2] in ('LA', 'LB', 'LP')]
extra = [r for r in rows if r['id'].startswith('LX')]
print('claims', len(claims), 'by sheet series', collections.Counter(r['id'][:2] for r in claims), '| extra items', len(extra))
def key(r):
    t = r['tier']
    return (r['final_verdict'], t if t in ('1', '2', '3') else 'n/a')
print('\nFINAL verdict by tier, the 122 claims:')
c = collections.Counter(key(r) for r in claims)
for k in sorted(c): print(' ', k, c[k])
print('verdict totals:', collections.Counter(r['final_verdict'] for r in claims))
print('\nFirst check verdicts (normalised):', collections.Counter(r['first_verdict'] for r in claims))
print('\nExtra items:', [(r['id'], r['final_verdict'], r['tier']) for r in extra])
# strict CONFIRMED new findings
conf = [r for r in rows if r['final_verdict'].startswith('CONFIRMED') and not r['final_verdict'].startswith('CONFIRMED IN PART')]
cip = [r for r in rows if r['final_verdict'] == 'CONFIRMED IN PART']
print('\nCONFIRMED (strict, incl. single-check extras):', collections.Counter(r['tier'] for r in conf), len(conf))
print('CONFIRMED IN PART:', collections.Counter(r['tier'] for r in cip), len(cip))
for t in '123': print(' tier', t, 'confirmed:', [(r['id'], r['studies']) for r in conf if r['tier'] == t])
print(' cip:', [(r['id'], r['studies'], r['tier']) for r in cip])
def sts(rs):
    s = set()
    for r in rs: s |= set(re.findall(r'OSD-\d+', r['studies']))
    return s
s1 = sts([r for r in conf if r['tier'] == '1']); s12 = sts([r for r in conf if r['tier'] in ('1', '2')]); sall = sts(conf)
print('\nstudies with a new strict-CONFIRMED finding: tier 1', len(s1), sorted(s1, key=lambda x: int(x[4:])))
print(' tier 1 or 2', len(s12), '| any tier', len(sall))
# overlap with earlier batches (studies appearing in any earlier CONFIRMED row, siblings included)
E = {1: set(), 2: set(), 3: set()}
for b, vc, tc in (('second', 'FINAL_verdict', 'tier'), ('third', 'final_verdict', 'tier'), ('fourth', 'final_verdict', 'tier')):
    for r in csv.DictReader(open(V + b + '_batch/consolidated.csv')):
        if r[vc] == 'CONFIRMED':
            for s in re.findall(r'OSD-\d+', r['studies']): E[int(r[tc][0])].add(s)
eall = E[1] | E[2] | E[3]
print('\nearlier confirmed rows name', len(eall), 'studies (siblings included)')
print('new studies also in an earlier confirmed row, any tier:', sorted(sall & eall, key=lambda x: int(x[4:])))
print('new tier-1 studies also earlier tier-1:', sorted(s1 & E[1]))
print('new tier-1 or 2 studies also earlier tier-1 or 2:', sorted(s12 & (E[1] | E[2]), key=lambda x: int(x[4:])))
# by reader
for rd in ('R1', 'R2', 'R3', 'R4', 'RP'):
    pass
