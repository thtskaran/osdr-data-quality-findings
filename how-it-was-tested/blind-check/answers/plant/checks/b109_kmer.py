"""B109 raw-read check: count reads matching leaf and root marker cDNAs by exact 25-mer matching.
Same marker sets and the same threshold as b109_classify.py (score = log2((leaf reads + 1)/(root reads + 1)), > 0 leaf).
Input: partial gzip FASTQ files (first ~16 MB of R1) in downloads
k-mers present in both classes are dropped. Reads are scanned at every 4th offset on the forward sequence; k-mers
are stored for both strands. Up to 250,000 reads per file."""
import glob
import gzip
import math
import os
import zlib

ROOT = "."
E = f"{ROOT}/downloads"
OUT = f"{ROOT}/blind-check/answers/plant/checks/b109_kmer.out.tsv"
K = 25
LEAF = {"AT1G67090", "AT5G38430", "AT5G38420", "AT1G29920", "AT1G29910", "AT2G34430", "AT5G54270", "AT3G54890",
        "AT1G06680", "AT5G66570"}
ROOTM = {"AT1G12560", "AT1G62980", "AT3G62680", "AT1G12040", "AT5G49270", "AT1G05260", "AT5G43350", "AT5G43370"}
COMP = str.maketrans("ACGTN", "TGCAN")


def rc(s):
    return s.translate(COMP)[::-1]


seqs = {}
name = None
for line in open(f"{E}/markers/markers_cdna.fa"):
    line = line.strip()
    if line.startswith(">"):
        name = line[1:]
        seqs[name] = []
    elif name:
        seqs[name].append(line.upper())
kmers = {}
for n, parts in seqs.items():
    gene = n.split("|")[0]
    cls = "leaf" if gene in LEAF else "root"
    s = "".join(parts)
    for strand in (s, rc(s)):
        for i in range(len(strand) - K + 1):
            km = strand[i:i + K]
            prev = kmers.get(km)
            if prev is None:
                kmers[km] = (cls, gene)
            elif prev[0] != cls:
                kmers[km] = ("both", "")
kmers = {k: v for k, v in kmers.items() if v[0] != "both"}


def reads(path, maxn=250000):
    """Yield sequences from a truncated gzip FASTQ without failing at the cut."""
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    buf = b""
    n = 0
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            try:
                buf += d.decompress(chunk)
            except zlib.error:
                break
            lines = buf.split(b"\n")
            buf = lines[-1]
            lines = lines[:-1]
            # keep complete records only
            usable = len(lines) - (len(lines) % 4)
            for j in range(0, usable, 4):
                yield lines[j + 1].decode()
                n += 1
                if n >= maxn:
                    return
            buf = b"\n".join(lines[usable:] + [buf])


rows = []
for path in sorted(glob.glob(f"{E}/fq217/*.part.gz")):
    label = os.path.basename(path).replace(".part.gz", "")
    total = 0
    cnt = {"leaf": 0, "root": 0}
    gene_cnt = {}
    for s in reads(path):
        total += 1
        for i in range(0, len(s) - K + 1, 4):
            hit = kmers.get(s[i:i + K])
            if hit:
                cnt[hit[0]] += 1
                gene_cnt[hit[1]] = gene_cnt.get(hit[1], 0) + 1
                break
    score = math.log2((cnt["leaf"] + 1) / (cnt["root"] + 1))
    rows.append((label, total, cnt["leaf"], cnt["root"], round(score, 2), "leaf" if score > 0 else "root",
                 ";".join(f"{g}:{c}" for g, c in sorted(gene_cnt.items()))))
with open(OUT, "w") as fh:
    fh.write("library\treads_scanned\tleaf_reads\troot_reads\tscore\tcall\tper_gene\n")
    for r in rows:
        fh.write("\t".join(map(str, r)) + "\n")
for r in rows:
    print(*r[:6], sep="\t")
print("kmers used", len(kmers))
