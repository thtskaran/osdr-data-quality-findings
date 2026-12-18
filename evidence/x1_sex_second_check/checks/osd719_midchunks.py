"""Better read-count estimate for OSD-719 raw R1 files: besides the first 10 MB (already cached) fetch 3 MB at 25 %, 50 % and 75 % of each file (HTTP range),
find a gzip member start inside the chunk, decompress, count reads and compressed bytes consumed -> bytes/read per position; estimate total reads = file size / mean bytes per read.
Usage: osd719_midchunks.py sample code size"""
import sys, io, gzip, zlib, urllib.request, json
s, d, size = sys.argv[1], sys.argv[2], int(sys.argv[3])
url = f"https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_{d}_L001_R1_raw.fastq.gz"
UA = {"User-Agent": "research-client/1.0 (research@example.org)"}
def rng(a, b):
    for t in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=dict(UA, Range=f"bytes={a}-{b}")), timeout=180).read()
        except Exception as e:
            import time; time.sleep(5)
    return b""
res = []
for frac in (0.25, 0.5, 0.75):
    a = int(size * frac); data = rng(a, a + 3_000_000)
    got = None
    i = 0
    while i < len(data) - 3:
        j = data.find(b"\x1f\x8b\x08", i)
        if j < 0: break
        try:
            do = zlib.decompressobj(16 + zlib.MAX_WBITS); out = do.decompress(data[j:])
            # consumed compressed bytes by this single member only; continue through following members
            nbytes = 0; txt = bytearray(out); pos = j
            rest = do.unused_data
            while rest:
                nbytes_member = len(data[j:]) - len(rest)
                do2 = zlib.decompressobj(16 + zlib.MAX_WBITS)
                try: o2 = do2.decompress(rest)
                except Exception: break
                txt += o2; rest = do2.unused_data
            lines = bytes(txt).split(b"\n")
            if len(lines) > 400 and lines[0].startswith(b"@") is False:
                lines = lines[1:]   # drop partial first line
            # align to a header line starting with @ followed by an index-like ' 1:N:0'
            k = next((m for m in range(min(8, len(lines))) if lines[m].startswith(b"@") and b" 1:N:" in lines[m]), None)
            if k is None: i = j + 3; continue
            lines = lines[k:]; n = (len(lines) - 1) // 4
            consumed = (len(data) - j) - len(rest)
            got = (n, consumed, a + j); break
        except Exception:
            i = j + 3
    if got: res.append(dict(frac=frac, reads=got[0], comp_bytes=got[1], bytes_per_read=got[1] / got[0]))
bpr = [r["bytes_per_read"] for r in res]
print(json.dumps(dict(sample=s, code=d, size=size, chunks=res)))
