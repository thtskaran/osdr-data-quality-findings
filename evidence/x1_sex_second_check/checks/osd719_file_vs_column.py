"""OSD-719: which pipeline column does each raw FASTQ (as listed in the runsheet) belong to?  Features computed from the first ~10 MB of each
R1 file (GC%, exact-duplicate rate, estimated read count from file size) are compared with NASA's own QC table (raw_percent_gc_f,
raw_percent_duplicates_f, raw_total_sequences_f) for every column; best one-to-one assignment by exhaustive/greedy matching."""
import warnings; warnings.filterwarnings("ignore")
import gzip, pandas as pd, numpy as np, itertools, collections
ROOT = "<project>/"
X = ROOT + "external/verification/x1_sex_second_check/"
fs = pd.read_csv(ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/osd719_filesize.tsv", sep="\t", header=None, names=["sample", "file", "size", "reads_in_chunk", "est_reads"])
feat = []
for _, r in fs.iterrows():
    seqs = collections.Counter(); gc = tot = 0
    fh = gzip.open(f"{X}raw_cache/719_s{r['sample']}_0.gz", "rt"); n = 0
    try:
        while True:
            h = fh.readline(); s = fh.readline().strip(); fh.readline(); q = fh.readline()
            if not q: break
            n += 1; seqs[s] += 1; gc += s.count("G") + s.count("C"); tot += len(s)
    except Exception: pass
    dup = 1 - len(seqs) / n
    feat.append(dict(sample=r["sample"], file=r["file"], n=n, gc=100 * gc / tot, dup_in_chunk=100 * dup, est_reads=r["est_reads"]))
F = pd.DataFrame(feat).set_index("sample")
q = pd.read_csv(ROOT + "data/OSD-719/GLDS-641_rna_seq_qc_metrics_GLbulkRNAseq.csv").set_index("sample")
Q = q[["raw_percent_gc_f", "raw_percent_duplicates_f", "raw_total_sequences_f"]].rename(columns={"raw_percent_gc_f": "col_gc", "raw_percent_duplicates_f": "col_dup", "raw_total_sequences_f": "col_reads"})
pd.set_option("display.width", 200)
print("files (runsheet sample -> file):"); print(F.round(1).to_string())
print("\nNASA QC per pipeline column:"); print(Q.round(1).to_string())
# cost: scaled differences in log reads and gc
cols = list(F.index)
def cost(i, j):
    return abs(np.log(F.loc[i, "est_reads"] / Q.loc[j, "col_reads"])) / 0.07 + abs(F.loc[i, "gc"] - Q.loc[j, "col_gc"]) / 1.0
M = np.array([[cost(i, j) for j in cols] for i in cols])
from scipy.optimize import linear_sum_assignment
ri, ci = linear_sum_assignment(M)
print("\nbest one-to-one assignment (file of runsheet sample -> pipeline column), cost:")
for a, b in zip(ri, ci): print(f"  file listed for sample {cols[a]:>3} -> column {cols[b]:>3}   cost {M[a,b]:.2f}   (own-column cost {M[a,a]:.2f})")
print("total cost best", M[ri, ci].sum().round(1), " identity assignment", np.trace(M).round(1))
