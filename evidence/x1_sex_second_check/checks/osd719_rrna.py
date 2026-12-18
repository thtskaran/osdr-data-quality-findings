"""Fraction of reads (first chunk of each raw R1) containing >=1 exact 31-mer of mouse 45S rRNA (Rn45s, NR_046233.2), compared with NASA's QC
'rrna_contamination' (%) of every pipeline column. Independent third feature for the file<->column question in OSD-719."""
import warnings; warnings.filterwarnings("ignore")
import gzip, pandas as pd, numpy as np
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"
seq = "".join(l.strip() for l in open(X + "markers/Rn45s_NR_046233.fa") if not l.startswith(">")).upper()
K = 31; comp = str.maketrans("ACGT", "TGCA")
def canon(s):
    r = s.translate(comp)[::-1]; return s if s < r else r
ks = {canon(seq[i:i + K]) for i in range(len(seq) - K + 1) if "N" not in seq[i:i + K]}
res = {}
for s in [10, 11, 12, 15, 16, 17, 18, 19, 20, 22, 23, 24]:
    fh = gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt"); n = hit = 0
    try:
        while True:
            h = fh.readline(); q = fh.readline().strip().upper(); fh.readline(); z = fh.readline()
            if not z: break
            n += 1
            if any(canon(q[i:i + K]) in ks for i in range(0, len(q) - K + 1, 3)): hit += 1
    except Exception: pass
    res[s] = 100 * hit / n
qc = pd.read_csv(ROOT + "data/OSD-719/GLDS-641_rna_seq_qc_metrics_GLbulkRNAseq.csv").set_index("sample").rrna_contamination
t = pd.DataFrame({"rRNA%_in_chunk_of_file_listed_for_sample": pd.Series(res), "NASA_QC_rRNA%_of_column": qc.reindex(list(res))})
print(t.round(1).to_string())
print("\nfile listed for sample S vs QC column C: |diff| matrix (rows files, cols columns), best column per file:")
d = pd.DataFrame({c: [abs(res[s] - qc[c]) for s in res] for c in res}, index=list(res))
print(d.idxmin(axis=1).to_string())
