import urllib.request, urllib.parse, zlib, time, os, json, hashlib, sys
CACHE = 'downloads/'
os.makedirs(CACHE, exist_ok=True)
UA = 'research-client/1.0'
_last = [0.0]
def _throttle():
    d = time.time() - _last[0]
    if d < 0.4: time.sleep(0.4 - d)
    _last[0] = time.time()

def head_reads(url, nreads=4000, nbytes=350_000, tries=4, keep_qual=False):
    key = hashlib.md5((url + str(nreads) + str(nbytes)).encode()).hexdigest()
    cp = os.path.join(CACHE, key + '.json')
    if os.path.exists(cp):
        return json.load(open(cp))
    err = None
    for t in range(tries):
        try:
            _throttle()
            req = urllib.request.Request(url, headers={'User-Agent': UA, 'Range': f'bytes=0-{nbytes-1}'})
            with urllib.request.urlopen(req, timeout=90) as r:
                status = r.status
                buf = b''
                while len(buf) < nbytes:
                    b = r.read(min(1 << 18, nbytes - len(buf)))
                    if not b: break
                    buf += b
            break
        except Exception as e:
            err = e; time.sleep(3 * (t + 1))
    else:
        raise RuntimeError(f'fetch failed {url}: {err!r}')
    out = bytearray(); data = buf
    while data:
        d = zlib.decompressobj(31)
        try:
            out += d.decompress(data)
        except zlib.error:
            break
        if d.unused_data and d.eof: data = d.unused_data
        else: break
    lines = bytes(out).decode('ascii', 'replace').split('\n')
    nrec = len(lines) // 4
    reads = [lines[4*i+1] for i in range(nrec)]
    names = [lines[4*i] for i in range(min(nrec, 3))]
    if len(out) and nrec and not (len(lines) % 4 == 1):   # last record may be cut
        reads = reads[:-1]
    res = {'url': url, 'status': status, 'bytes': len(buf), 'n_available': len(reads), 'reads': reads[:nreads], 'names': names}
    if len(reads) < 500:
        raise RuntimeError(f'too few reads ({len(reads)}, {len(buf)} bytes) from {url}')
    json.dump(res, open(cp, 'w'))
    return res

def compare(X, E, nreads=4000):
    n = min(len(X), len(E), nreads)
    if n == 0: return None
    ex = sum(1 for i in range(n) if X[i] == E[i])
    co = sum(1 for i in range(n) if len(X[i]) >= 20 and X[i] in E[i])
    km = set()
    for e in E[:nreads]:
        for j in range(0, max(1, len(e) - 31)):
            km.add(e[j:j+32])
    cand = [x for x in X[:nreads] if len(x) >= 32]
    s32 = sum(1 for x in cand if x[(len(x)-32)//2:(len(x)-32)//2+32] in km) / max(1, len(cand))
    return {'n': n, 'exact': ex / n, 'contained': co / n, 'set32': s32}
