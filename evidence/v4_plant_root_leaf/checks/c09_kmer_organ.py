"""C09: organ call for each partial read file by exact k-mer matching against a marker-transcript panel.
- Panel: every cDNA isoform of the genes in markers.py, from Ensembl REST (Arabidopsis thaliana, TAIR10).
- k = 25, both strands. k-mers that occur in more than one panel class (LEAF / ROOT / HK) are discarded.
- A read is counted for a gene when >= 2 of its k-mers (sampled every 4 bases) hit that gene's k-mers.
- Up to MAXREADS reads from the start of each file (truncated gzip handled by streaming decompression).
Also records the first read header, read length, and a fingerprint of the first 2000 read sequences,
used to test which archive run each NASA merged file starts with.
Files whose name contains ".interleaved." (NCBI SRA stream) are read as mate1/mate2 alternating; mate 1 only is used.
Usage: scripts/pyrun.sh <this> <ensembl fasta dir> <out tsv> <file1.gz> [file2.gz ...]
"""
import sys, os, zlib, glob, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from markers import LEAF, ROOT, HK
K = 25; STEP = 4; MAXREADS = 250000; NFP = 2000
cls_of = {**{g: "LEAF" for g in LEAF}, **{g: "ROOT" for g in ROOT}, **{g: "HK" for g in HK}}
comp = str.maketrans("ACGTN", "TGCAN")
rc = lambda s: s.translate(comp)[::-1]

def load_panel(d):
    km = {}
    for f in glob.glob(os.path.join(d, "*.fa")):
        gene = os.path.basename(f)[:-3]
        seqs, cur = [], []
        for line in open(f):
            line = line.strip()
            if line.startswith(">"):
                if cur: seqs.append("".join(cur)); cur = []
            elif line: cur.append(line.upper())
        if cur: seqs.append("".join(cur))
        for s in seqs:
            for t in (s, rc(s)):
                for i in range(len(t) - K + 1):
                    km.setdefault(t[i:i + K], set()).add(gene)
    # k-mers shared across classes are dropped; k-mers shared within a class (gene families such as RBCS,
    # LHCB1) are kept and attributed to the alphabetically first gene of the family
    out = {}
    for k, gs in km.items():
        if len({cls_of[g] for g in gs}) > 1: continue
        out[k] = sorted(gs)[0]
    return out

def reads(path):
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)
    buf = b""
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk: break
            try:
                data = d.decompress(chunk)
            except zlib.error:
                break
            while d.unused_data:   # concatenated gzip members
                rest = d.unused_data; d = zlib.decompressobj(16 + zlib.MAX_WBITS)
                try: data += d.decompress(rest)
                except zlib.error: break
            buf += data
            lines = buf.split(b"\n")
            n = (len(lines) - 1) // 4 * 4
            for i in range(0, n, 4):
                yield lines[i].decode(), lines[i + 1].decode()
            buf = b"\n".join(lines[n:])

panel = load_panel(sys.argv[1])
print("panel k-mers:", len(panel), " genes:", len(set(panel.values())), file=sys.stderr)
rows = []
for path in sys.argv[3:]:
    n = 0; cnt = {}; first = None; lens = 0; fp = []
    inter = ".interleaved." in os.path.basename(path)   # NCBI stream: mate1, mate2, mate1, ... -> keep mate 1
    for j, (h, s) in enumerate(reads(path)):
        if inter and j % 2 == 1: continue
        if first is None: first = h
        n += 1; lens += len(s)
        if len(fp) < NFP: fp.append(s)
        hits = {}
        for i in range(0, len(s) - K + 1, STEP):
            g = panel.get(s[i:i + K])
            if g: hits[g] = hits.get(g, 0) + 1
        if hits:
            g, c = max(hits.items(), key=lambda x: x[1])
            if c >= 2: cnt[g] = cnt.get(g, 0) + 1
        if n >= MAXREADS: break
    tot = {c: sum(v for g, v in cnt.items() if cls_of[g] == c) for c in ("LEAF", "ROOT", "HK")}
    per_m = {c: tot[c] / n * 1e6 if n else 0 for c in tot}
    import math
    ratio = math.log2((tot["LEAF"] + 1) / (tot["ROOT"] + 1))
    # first-pass rule (log2 ratio > 2 / < -2) failed on the root controls (root libraries sit at log2 ~ 0 because
    # photosynthesis transcripts are not absent from roots); replaced by the rule calibrated on the controls:
    call = ("LEAF" if per_m["LEAF"] > 20000 and per_m["ROOT"] < 200 else
            "ROOT" if per_m["ROOT"] > 500 and per_m["LEAF"] < 10000 else "UNCLEAR")
    fph = hashlib.md5("\n".join(fp).encode()).hexdigest()
    rows.append(dict(file=os.path.basename(path), reads=n, mean_len=round(lens / max(n, 1), 1), first_header=first,
                     leaf=tot["LEAF"], root=tot["ROOT"], hk=tot["HK"], leaf_per_M=round(per_m["LEAF"]),
                     root_per_M=round(per_m["ROOT"]), hk_per_M=round(per_m["HK"]), log2_leaf_root=round(ratio, 2),
                     call=call, fp_md5_first2000=fph, genes=json.dumps(dict(sorted(cnt.items())))))
    print(f"{os.path.basename(path)}\t{n}\t{call}\t{ratio:.2f}", file=sys.stderr)
    # store first 2000 sequences for cross-file identity tests
    with open(sys.argv[2] + "." + os.path.basename(path) + ".first2000.txt", "w") as o:
        o.write("\n".join(fp))
import csv
with open(sys.argv[2], "w", newline="") as o:
    w = csv.DictWriter(o, fieldnames=list(rows[0].keys()), delimiter="\t"); w.writeheader(); w.writerows(rows)
