"""Count reads containing exact 31-mers of sex-marker transcripts. K-mers shared by a Y marker and any X
gametolog or between genes are dropped (they would be ambiguous). Canonical k-mers (both strands).
Usage: kmer_scan.py <markers.json> <nreads> <file.fastq.gz> [more files...]   (reads of ALL files are pooled
per sample; stdin if file is '-')"""
import sys, json, gzip
K = 31
comp = str.maketrans("ACGT", "TGCA")
def canon(s):
    r = s.translate(comp)[::-1]
    return s if s < r else r
def build(path, bl=None):
    m = json.load(open(path))
    owner = {}
    for g, d in m.items():
        s = (d.get("cds") or d["seq"]).upper()   # coding genes: CDS only; Xist: full transcript
        for i in range(len(s) - K + 1):
            km = s[i:i + K]
            if "N" in km: continue
            c = canon(km)
            owner.setdefault(c, set()).add(g)
    idx = {}
    for c, gs in owner.items():
        if len(gs) == 1:
            g = next(iter(gs))
            if m[g]["role"] != "Xhom" and (bl is None or c not in bl):
                idx[c] = g
    return m, idx
if __name__ == "__main__":
    args = sys.argv[1:]
    bl = None
    if args[2].startswith("--bl="):
        bl = set(open(args[2][5:]).read().split()); args = args[:2] + args[3:]
        sys.argv = [sys.argv[0]] + args
    m, idx = build(sys.argv[1], bl); n = int(sys.argv[2])
    genes = [g for g in m if m[g]["role"] != "Xhom"]
    cnt = {g: 0 for g in genes}; tot = 0
    for f in sys.argv[3:]:
        fh = sys.stdin if f == "-" else gzip.open(f, "rt")
        k = 0
        while k < n:
            try:
                h = fh.readline()
                if not h: break
                s = fh.readline().strip().upper(); fh.readline(); q = fh.readline()
                if not q: break          # record cut by the range request
            except (EOFError, OSError, Exception):
                break                      # truncated gzip at end of the partial download
            k += 1; tot += 1
            hit = set()
            for i in range(0, len(s) - K + 1, 1):
                c = canon(s[i:i + K])
                g = idx.get(c)
                if g: hit.add(g)
            for g in hit: cnt[g] += 1
    print(json.dumps({"reads": tot, "counts": cnt}))
