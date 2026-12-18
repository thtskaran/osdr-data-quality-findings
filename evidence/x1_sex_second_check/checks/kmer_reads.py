"""Print reads (first n) that hit marker k-mers of a gene. Usage: kmer_reads.py markers gene file.gz n"""
import sys, gzip
sys.path.insert(0, "<project>/research_notes/NASA record verification/x1_sex_second_check/checks")
from kmer_scan import build, canon, K
m, idx = build(sys.argv[1]); g = sys.argv[2]
fh = gzip.open(sys.argv[3], "rt"); n = 0
try:
    while n < int(sys.argv[4]):
        h = fh.readline(); s = fh.readline().strip(); fh.readline(); q = fh.readline()
        if not q: break
        n += 1
        if any(idx.get(canon(s[i:i + K].upper())) == g for i in range(len(s) - K + 1)): print(h.strip()[:60], s)
except Exception: pass
