import csv, os, collections
D = 'how-it-was-tested/read-level-comparison/'
C = D + 'checks/'
def f(x): return float(x) if x not in ('', None) else None
def ident(r, who):
    v = f(r.get(f'{who}_contained')); e = f(r.get(f'{who}_exact'))
    if v is None: return None
    return v
def cls(r, who):
    c = f(r.get(f'{who}_contained')); s = f(r.get(f'{who}_set32')); ex = f(r.get(f'{who}_exact'))
    if c is None: return 'NA'
    c = max(c, ex)
    if c >= 0.95: return 'IDENTICAL'
    if c <= 0.02: return 'NOT'
    return 'UNCLEAR'
out = []
summ = collections.defaultdict(collections.Counter)
for st in ('720', '825', '871'):
    p = C + f'rna_{st}_rows.csv'
    if not os.path.exists(p): continue
    for r in csv.DictReader(open(p)):
        if r.get('error'): out.append(dict(study=st, sample=r['gsm'], file=r['nasa_file'], verdict='FETCH ERROR ' + r['error'])); continue
        disp = r['disputed'] == 'True'
        co, cl, th = cls(r, 'own'), cls(r, 'claimed'), cls(r, 'third')
        if disp:
            v = 'CONFIRMED' if (cl == 'IDENTICAL' and co == 'NOT') else ('CONTRADICTED' if (co == 'IDENTICAL' and cl == 'NOT') else 'UNCLEAR')
        else:
            v = 'CONTROL_OK' if (co == 'IDENTICAL' and th == 'NOT') else ('CONTROL_FAIL' if co == 'NOT' else 'UNCLEAR')
        if v == 'UNCLEAR' and 'trimmed' in r['filetype']:
            so, sc, st3 = f(r['own_set32']), f(r['claimed_set32']), f(r['third_set32'])
            if disp and sc >= 0.95 and so <= 0.5 and st3 <= 0.5: v = 'CONFIRMED_ORDER_FREE'
            elif (not disp) and so >= 0.95 and st3 <= 0.5: v = 'CONTROL_OK_ORDER_FREE'
        out.append(dict(study=st, nasa_sample=r['gsm'], nasa_file=r['nasa_file'], mate=r['mate'], filetype=r['filetype'], disputed=disp, reads=r['n_nasa_reads'],
                        own_run=r['own_run'], share_own_inorder=r['own_contained'], own_exact=r['own_exact'], own_set32=r['own_set32'],
                        claimed_run=r['claimed_run'], share_claimed_inorder=r['claimed_contained'], claimed_exact=r['claimed_exact'], claimed_set32=r['claimed_set32'],
                        third_run=r['third_run'], third_inorder=r['third_contained'], third_set32=r['third_set32'], verdict=v))
        summ[(st, 'disputed' if disp else 'control', r['filetype'][:1], r['mate'])][v] += 1
if out:
    with open(D + 'rna_verdicts.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, list(out[0].keys())); w.writeheader(); w.writerows(out)
for k, v in sorted(summ.items()): print(k, dict(v))
# SRR-named studies
for st in ('86', '340', '350', '391'):
    p = C + f'srr_{st}_rows.csv'
    if not os.path.exists(p): continue
    rows = list(csv.DictReader(open(p)))
    c = collections.Counter()
    for r in rows:
        if r.get('error'): c['error'] += 1; continue
        a = cls(r, 'attached'); o = cls(r, 'own') if r.get('own_contained') else 'NA'
        c[(('own=attached' if r['attached_is_own'] == 'True' else 'attached!=own'), 'file=attached:' + a, 'file~own:' + o)] += 1
    print(st, dict(c))
