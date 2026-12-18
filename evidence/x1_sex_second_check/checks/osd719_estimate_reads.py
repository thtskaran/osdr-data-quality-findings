"""Combine first-chunk and 25/50/75 percent chunk bytes-per-read to estimate total reads of each OSD-719 R1 file, then compare with NASA's per-column 'Total reads processed'.
Tests: (i) identity mapping (file listed for sample S = column S) and (ii) best one-to-one assignment (Hungarian)."""
import warnings; warnings.filterwarnings("ignore")
import json, gzip, re, numpy as np, pandas as pd
from scipy.optimize import linear_sum_assignment
ROOT = "<project>/"; C = ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/"; X = ROOT + "external/verification/x1_sex_second_check/"
mid = {}
for l in open(C + "osd719_midchunks.jsonl"):
    j = json.loads(l); mid[int(j["sample"])] = j
isz = pd.read_csv(C + "osd719_isize.tsv", sep="\t").set_index("sample")
rows = []
for s, j in sorted(mid.items()):
    n0 = sum(1 for _ in gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt")) // 4 if False else None
    fh = gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt"); n = 0
    try:
        while True:
            a = fh.readline(); b = fh.readline(); c = fh.readline(); d = fh.readline()
            if not d: break
            n += 1
    except Exception: pass
    bpr = [10000001 / n] + [c["bytes_per_read"] for c in j["chunks"]]
    size = j["size"]
    rows.append(dict(sample=s, file=j["code"], size=size, bpr_mean=np.mean(bpr), bpr_sd=np.std(bpr), est_reads=size / np.mean(bpr)))
E = pd.DataFrame(rows).set_index("sample")
rep = {}
for s in E.index:
    t = open(f"{ROOT}data/OSD-719/GLDS-641_rna_seq_{s}_R1_GLbulkRNAseq_trimming_report.txt").read()
    rep[s] = int(re.search(r"Total reads processed:\s+([\d,]+)", t).group(1).replace(",", ""))
E["NASA_total_reads_col"] = pd.Series(rep)
S = list(E.index)
M = np.array([[abs(np.log(E.est_reads[i] / E.NASA_total_reads_col[j])) for j in S] for i in S])
ri, ci = linear_sum_assignment(M)
E["best_column"] = [S[c] for c in ci]
E["rel_err_identity_%"] = [100 * (E.est_reads[s] / E.NASA_total_reads_col[s] - 1) for s in S]
E["rel_err_best_%"] = [100 * (E.est_reads[S[r]] / E.NASA_total_reads_col[S[c]] - 1) for r, c in zip(ri, ci)]
pd.set_option("display.width", 200)
print(E.round(1)[["file", "est_reads", "NASA_total_reads_col", "rel_err_identity_%", "best_column", "rel_err_best_%"]].to_string())
print("\nmean |err| identity %.1f %%; best assignment %.1f %%" % (E["rel_err_identity_%"].abs().mean(), E["rel_err_best_%"].abs().mean()))
E.round(2).to_csv(C + "osd719_estimate_reads.tsv", sep="\t")
