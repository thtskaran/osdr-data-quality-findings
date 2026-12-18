"""C12: organ call for bisulfite (WGBS) read files from the fraction of reads that come from the chloroplast genome.
Leaf cells carry far more chloroplast genome copies than root cells, so the chloroplast read fraction is a
DNA-level organ marker. Plastid DNA is essentially unmethylated, so its bisulfite reads match the fully
converted plastome. Method: reference NC_000932.1 (both strands) converted in silico C->T and, separately,
G->A; each read is converted the same two ways; k = 31 exact matching of 3-letter k-mers sampled every
6 bases; a read is chloroplast if >= 2 sampled k-mers hit. Mate 1 only (NCBI stream is interleaved).
Usage: scripts/pyrun.sh <this> <plastome fasta> <out tsv> <file1.gz> [...]
"""
import sys, os, zlib
K = 31; STEP = 6; MAXREADS = 200000
comp = str.maketrans("ACGTN", "TGCAN")
seq = "".join(l.strip() for l in open(sys.argv[1]) if not l.startswith(">")).upper()
strands = [seq, seq.translate(comp)[::-1]]
CT = str.maketrans("C", "T"); GA = str.maketrans("G", "A")
ref = {"CT": set(), "GA": set()}
for s in strands:
    for name, tr in (("CT", CT), ("GA", GA)):
        t = s.translate(tr)
        for i in range(len(t) - K + 1):
            ref[name].add(t[i:i + K])
print("k-mers CT", len(ref["CT"]), "GA", len(ref["GA"]), file=sys.stderr)

def reads(path):
    d = zlib.decompressobj(16 + zlib.MAX_WBITS); buf = b""
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk: break
            try: data = d.decompress(chunk)
            except zlib.error: break
            buf += data
            lines = buf.split(b"\n"); n = (len(lines) - 1) // 4 * 4
            for i in range(0, n, 4): yield lines[i].decode(), lines[i + 1].decode()
            buf = b"\n".join(lines[n:])

rows = []
for p in sys.argv[3:]:
    n = cp = 0; cbase = tot = 0; first = None
    inter = ".interleaved." in os.path.basename(p)
    for j, (h, s) in enumerate(reads(p)):
        if inter and j % 2: continue
        if first is None: first = h
        n += 1
        cbase += s.count("C"); tot += len(s)
        hit = False
        for name, tr in (("CT", CT), ("GA", GA)):
            t = s.translate(tr); r = ref[name]; c = 0
            for i in range(0, len(t) - K + 1, STEP):
                if t[i:i + K] in r:
                    c += 1
                    if c >= 2: hit = True; break
            if hit: break
        cp += hit
        if n >= MAXREADS: break
    rows.append((os.path.basename(p), n, cp, round(100 * cp / max(n, 1), 2), round(100 * cbase / max(tot, 1), 2), first))
    print(f"{rows[-1][0]}\t{n}\t{rows[-1][3]}%", file=sys.stderr)
with open(sys.argv[2], "w") as o:
    o.write("file\treads\tchloroplast_reads\tchloroplast_pct\tpct_C_in_reads\tfirst_header\n")
    for r in rows: o.write("\t".join(map(str, r)) + "\n")
