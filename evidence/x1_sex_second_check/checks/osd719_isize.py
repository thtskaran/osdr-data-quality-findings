"""Exact uncompressed size of every OSD-719 R1 fastq.gz from the gzip trailer (last 4 bytes = ISIZE mod 2^32; HTTP range request of 4 bytes) and
reads = size / mean record bytes (mean from the first ~220k reads). Compare with NASA's per-column 'Total reads processed' (trimming reports)."""
import warnings; warnings.filterwarnings("ignore")
import urllib.request, struct, gzip, time, pandas as pd, numpy as np, re
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"
UA = {"User-Agent": "research-client/1.0 (research@example.org)"}
files = {10: "D32_S9", 11: "D36_S10", 12: "D48_S6", 15: "D42_S2", 16: "D56_S3", 17: "D60_S4", 18: "D29_S11", 19: "D33_S7", 20: "D45_S8", 22: "D57_S12", 23: "D65_S5", 24: "D73_S1"}
def rng(url, a, b):
    req = urllib.request.Request(url, headers=dict(UA, Range=f"bytes={a}-{b}")); r = urllib.request.urlopen(req, timeout=120); return r.read(), r.headers.get("Content-Range")
rep = {}
for s in files:
    t = open(f"{ROOT}data/OSD-719/GLDS-641_rna_seq_{s}_R1_GLbulkRNAseq_trimming_report.txt").read()
    rep[s] = int(re.search(r"Total reads processed:\s+([\d,]+)", t).group(1).replace(",", ""))
rows = []
for s, d in files.items():
    url = f"https://osdr.nasa.gov/geode-py/ws/studies/OSD-719/download?source=datamanager&file=GLDS-641_rna-seq_{d}_L001_R1_raw.fastq.gz"
    _, cr = rng(url, 0, 0); size = int(cr.split("/")[1])
    tail, _ = rng(url, size - 4, size - 1); isz = struct.unpack("<I", tail)[0]
    fh = gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt"); tot = n = 0
    try:
        while True:
            a = fh.readline(); b = fh.readline(); c = fh.readline(); e = fh.readline()
            if not e: break
            tot += len(a) + len(b) + len(c) + len(e); n += 1
    except Exception: pass
    rec = tot / n
    # choose k so that reads is between 5M and 80M
    cands = [(isz + k * 2 ** 32) / rec for k in range(0, 8)]
    rows.append(dict(sample=s, file=d, gz_bytes=size, isize_mod=isz, mean_record_bytes=round(rec, 2), reads_candidates_M=[round(c / 1e6, 2) for c in cands if 5e6 < c < 80e6], NASA_total_reads_of_column_M=round(rep[s] / 1e6, 2)))
    time.sleep(1)
df = pd.DataFrame(rows); pd.set_option("display.width", 250); print(df.to_string(index=False))
df.to_csv(ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/osd719_isize.tsv", sep="\t", index=False)
