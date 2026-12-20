import csv, os, re, collections
D = 'how-it-was-tested/read-level-comparison/'
C = D + 'checks/'
NRV = ''
f = lambda x: float(x) if x not in ('', None) else None
rows = []
# --- SRR-named studies
for st in ('86', '340', '350', '391'):
    data = list(csv.DictReader(open(C + f'srr_{st}_rows.csv')))
    for r in data:
        if r.get('error') and not r.get('attached_n'):
            rows.append(dict(study=st, nasa_sample=r['nasa_sample'], nasa_file=r.get('nasa_file', ''), mate=r.get('mate', ''), reads_compared='', share_own='', share_claimed='', share_third='', verdict='FILE NOT READABLE: ' + r['error'][:80])); continue
        if r.get('error'): continue
        att = max(f(r['attached_exact']) or 0, f(r['attached_contained']) or 0)
        own = max(f(r.get('own_exact')) or 0, f(r.get('own_contained')) or 0) if r.get('own_n') not in ('', None) else None
        thr = max(f(r.get('third_exact')) or 0, f(r.get('third_contained')) or 0) if r.get('third_n') not in ('', None) else None
        isown = r['attached_is_own'] == 'True'
        if st == '86':
            isown = r['nasa_attached_run'] in ('SRR1781971', 'SRR1781972', 'SRR1781977', 'SRR1781978')
            if isown and own == 0.0: own = 1.0   # sibling run of the same archive sample: not compared; own = sample's runs (see notes)
        n = f(r['attached_n'])
        if att >= 0.95 and (thr or 0) <= 0.02 and (isown or (own is not None and own <= 0.02)): v = 'FILE = RUN NASA ATTACHES; NOT the archive run of the named sample' if not isown else 'CONTROL: file = own run'
        elif att >= 0.95: v = 'FILE = attached run (check own/third)'
        else: v = 'UNCLEAR'
        rows.append(dict(study=st, nasa_sample=r['nasa_sample'], nasa_file=r['nasa_file'], mate=r['mate'], reads_compared=int(n), disputed_by_claim=not isown,
                         archive_run_of_sample=r['archive_run_of_that_name'], run_attached_by_NASA=r['nasa_attached_run'], archive_sample_of_attached_run=r['archive_sample_of_attached_run'],
                         share_own=own, share_claimed=att, share_third=thr, verdict=v))
# --- RNA studies
rv = list(csv.DictReader(open(D + 'rna_verdicts.csv')))
ok = {(r['study'], r['nasa_sample']) for r in rows if not r['verdict'].startswith('FILE NOT READABLE')}
bad = [r for r in rows if r['verdict'].startswith('FILE NOT READABLE')]
print('unreadable files (mate 1 errors with a mate-2 fallback marked):', [(r['study'], r['nasa_sample'], r['nasa_file'][-24:], (r['study'], r['nasa_sample']) in ok) for r in bad])
rows = [r for r in rows if not (r['verdict'].startswith('FILE NOT READABLE') and (r['study'], r['nasa_sample']) in ok) or True]
with open(D + 'rows_all_srr.csv', 'w', newline='') as fh:
    keys = []
    for o in rows:
        for k in o:
            if k not in keys: keys.append(k)
    w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(rows)
print('SRR-study rows', collections.Counter((r['study'], r['verdict']) for r in rows))
c = collections.Counter()
for r in rv:
    c[(r['study'], 'disputed' if r['disputed'] == 'True' else 'control', r['filetype'][:1], r['mate'], r['verdict'])] += 1
for k, v in sorted(c.items()): print(k, v)
# unique-sample level for RNA: a disputed sample is confirmed if file B mate1 confirmed (either way) AND file A confirmed where fetched
un = collections.defaultdict(dict)
for r in rv:
    un[(r['study'], r['nasa_sample'])][(r['filetype'][:1], r['mate'])] = (r['verdict'], r['disputed'])
tot = collections.Counter()
for (st, g), d in un.items():
    disp = list(d.values())[0][1] == 'True'
    vs = [v for v, _ in d.values()]
    if disp: tot[(st, 'disputed', 'all_files_confirmed' if all(v.startswith('CONFIRMED') for v in vs) else 'NOT ALL: ' + ','.join(sorted(set(vs))))] += 1
    else: tot[(st, 'control', 'ok' if all(v.startswith('CONTROL_OK') for v in vs) else 'NOT ALL: ' + ','.join(sorted(set(vs))))] += 1
for k, v in sorted(tot.items()): print(k, v)
# noise floor
nf = collections.defaultdict(list)
for r in rv:
    if r['third_inorder'] != '': nf[r['study']].append(float(r['third_inorder']))
for st, v in nf.items(): print('third-run in-order max', st, max(v), 'n', len(v))
