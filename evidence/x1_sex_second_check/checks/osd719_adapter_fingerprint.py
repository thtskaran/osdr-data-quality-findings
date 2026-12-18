"""Library fingerprint independent of sex genes: % of R1 reads in the first chunk of each raw file that contain the trimmed adapter (CTGTCTCTTATA),
and % of reads with Ns/short? vs the 'Reads with adapters' percentage in NASA's trim_galore report of every processed column (R1)."""
import warnings; warnings.filterwarnings("ignore")
import gzip, re, pandas as pd, numpy as np
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"
S = [10, 11, 12, 15, 16, 17, 18, 19, 20, 22, 23, 24]
raw = {}
for s in S:
    fh = gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt"); n = a = 0; L = 0
    try:
        while True:
            h = fh.readline(); q = fh.readline().strip().upper(); fh.readline(); z = fh.readline()
            if not z: break
            n += 1; a += ("CTGTCTCTTATA" in q); L += len(q)
    except Exception: pass
    raw[s] = 100 * a / n
rep = {}
for s in S:
    t = open(f"{ROOT}data/OSD-719/GLDS-641_rna_seq_{s}_R1_GLbulkRNAseq_trimming_report.txt").read()
    m = re.search(r"Reads with adapters:\s+([\d,]+) \(([\d.]+)%\)", t); rep[s] = float(m.group(2))
M = pd.DataFrame({c: [abs(raw[f] - rep[c]) for f in S] for c in S}, index=S)
print(pd.DataFrame({"raw_chunk_%_reads_with_adapter(file listed for sample)": raw, "NASA_report_%_reads_with_adapters(column)": rep}).round(1).to_string())
print("best column per file:", M.idxmin(axis=1).to_dict())
