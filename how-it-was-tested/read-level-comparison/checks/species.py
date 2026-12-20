import sys, csv, re, gzip, json, os, urllib.request, time
import numpy as np
sys.path.insert(0, 'how-it-was-tested/read-level-comparison/checks')
from readlib import *
B1 = 'downloads/'
which = sys.argv[1]
K = 21; SCALE = 64
MASK = np.uint64((1 << (2 * K)) - 1)
LUT = np.full(256, 255, np.uint8)
for i, c in enumerate(b'ACGT'): LUT[c] = i
def hashmix(x):
    x = x.copy()
    x ^= x >> np.uint64(33); x *= np.uint64(0xff51afd7ed558ccd); x ^= x >> np.uint64(33)
    x *= np.uint64(0xc4ceb9fe1a85ec53); x ^= x >> np.uint64(33)
    return x
def sketch_seq(seq_bytes):
    """seq_bytes: bytes of one sequence (uppercase). returns np.uint64 array of kept canonical kmer hashes"""
    a = LUT[np.frombuffer(seq_bytes, np.uint8)]
    n = len(a)
    if n < K: return np.zeros(0, np.uint64)
    good = a < 4
    a = np.where(good, a, 0).astype(np.uint64)
    fwd = np.zeros(n - K + 1, np.uint64)
    for i in range(K):
        fwd = (fwd << np.uint64(2)) | a[i:n - K + 1 + i]
    comp = np.uint64(3) - a
    rev = np.zeros(n - K + 1, np.uint64)
    for i in range(K):
        rev |= comp[i:n - K + 1 + i] << np.uint64(2 * i)
    # valid windows: no N
    cs = np.concatenate([[0], np.cumsum(~good)])
    ok = (cs[K:] - cs[:-K]) == 0
    can = np.minimum(fwd, rev)[ok]
    h = hashmix(can)
    return h[(h % np.uint64(SCALE)) == 0]
def sketch_assembly(path):
    parts = []; head = None; cur = []
    with gzip.open(path, 'rb') as f:
        for line in f:
            if line.startswith(b'>'):
                if head is None: head = line[1:].decode().strip()
                if cur: parts.append(sketch_seq(b''.join(cur).upper())); cur = []
            else: cur.append(line.strip())
    if cur: parts.append(sketch_seq(b''.join(cur).upper()))
    return head, np.unique(np.concatenate(parts))
def sketch_reads(reads):
    return np.unique(np.concatenate([sketch_seq(r.upper().encode()) for r in reads]))
# --- assemblies
import json as _j
fl = list(_j.load(open(B1 + f'files_{which}.json'))['studies'].values())[0]['study_files']
asm = [x['file_name'] for x in fl if re.search(r'_(genomic)\.(fna|fasta)\.gz$', x['file_name'])]
base = f'https://osdr.nasa.gov/geode-py/ws/studies/OSD-{which}/download?source=datamanager&file='
adir = B1 + f'asm_{which}/'; os.makedirs(adir, exist_ok=True)
sk = {}
for n in asm:
    p = adir + n
    if not os.path.exists(p):
        time.sleep(0.4)
        req = urllib.request.Request(base + n, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=300) as r, open(p + '.part', 'wb') as o:
            while True:
                b = r.read(1 << 20)
                if not b: break
                o.write(b)
        os.replace(p + '.part', p)
    head, s = sketch_assembly(p)
    gca = re.search(r'(GC[AF]_\d+\.\d)', n).group(1)
    sk[gca] = (head, s, n)
    print('asm', gca, len(s), head[:100], flush=True)
# --- rows
out = []
srr_rows = list(csv.DictReader(open(f'how-it-was-tested/read-level-comparison/checks/srr_{which}_rows.csv')))
seen = set()
for r in srr_rows:
    if r.get('error') or r['nasa_attached_run'] in seen: continue
    seen.add(r['nasa_attached_run'])
    try:
        X = head_reads(base + r['nasa_file'], nreads=6000, nbytes=800_000)
    except Exception as e:
        print('SKIP', r['nasa_sample'], repr(e)[:100], flush=True); continue
    rs = sketch_reads(X['reads'])
    sc = {g: float(np.isin(rs, s).mean()) for g, (h, s, n) in sk.items()}
    best = sorted(sc.items(), key=lambda kv: -kv[1])
    out.append(dict(study=which, nasa_sample=r['nasa_sample'], run=r['nasa_attached_run'], n_reads=len(X['reads']), n_read_kmers=len(rs),
                    best_gca=best[0][0], best_score=round(best[0][1], 4), best_header=sk[best[0][0]][0][:120],
                    second_gca=best[1][0], second_score=round(best[1][1], 4), second_header=sk[best[1][0]][0][:120]))
    print(r['nasa_sample'], best[0][0], round(best[0][1], 3), round(best[1][1], 3), flush=True)
keys = list(out[0].keys())
with open(f'how-it-was-tested/read-level-comparison/checks/species_{which}.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(out)
