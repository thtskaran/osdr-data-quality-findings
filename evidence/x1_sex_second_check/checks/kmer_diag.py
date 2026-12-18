"""Where in a marker transcript do hits fall? Usage: kmer_diag.py markers.json gene file.gz nreads"""
import sys, json, gzip, collections
sys.path.insert(0, "<project>/research_notes/NASA record verification/x1_sex_second_check/checks")
from kmer_scan import build, canon, K
m, idx = build(sys.argv[1]); g = sys.argv[2]
seq = m[g]["seq"].upper(); pos = {}
for i in range(len(seq) - K + 1): pos.setdefault(canon(seq[i:i + K]), i)
c = collections.Counter(); n = 0
fh = gzip.open(sys.argv[3], "rt")
try:
    while n < int(sys.argv[4]):
        h = fh.readline(); s = fh.readline().strip().upper(); fh.readline(); q = fh.readline()
        if not q: break
        n += 1
        for i in range(len(s) - K + 1):
            k = canon(s[i:i + K])
            if idx.get(k) == g: c[pos[k] // 100 * 100] += 1
except Exception: pass
print(n, "reads;", g, "hits by 100-nt window of transcript:", sorted(c.items()))
