"""Make a blacklist of marker k-mers that occur in reads of samples of the OPPOSITE sex (decided by the processed count table).
Usage: kmer_blacklist.py <markers.json> <role X|Y> <nreads> <out.txt> <files...>
role X: Xist k-mers found in reads of male samples are blacklisted; role Y: Y-gene k-mers found in reads of female samples."""
import sys, gzip
sys.path.insert(0, "<project>/research_notes/NASA record verification/x1_sex_second_check/checks")
from kmer_scan import build, canon, K
m, idx = build(sys.argv[1]); role = sys.argv[2]; n = int(sys.argv[3])
bad = set()
for f in sys.argv[5:]:
    fh = gzip.open(f, "rt"); k = 0
    try:
        while k < n:
            h = fh.readline(); s = fh.readline().strip().upper(); fh.readline(); q = fh.readline()
            if not q: break
            k += 1
            for i in range(len(s) - K + 1):
                c = canon(s[i:i + K]); g = idx.get(c)
                if g and m[g]["role"] == role: bad.add(c)
    except Exception: pass
open(sys.argv[4], "w").write("\n".join(sorted(bad)))
print(len(bad), "k-mers blacklisted")
