"""Sample-identity fingerprint for OSD-719: for each cached raw R1 chunk count reads hitting 31-mers of ~50 variable abundant genes; correlate that
profile (log CPM) with NASA's processed profile of each column (log CPM, RSEM). Prints the 12x12 Spearman matrix; diagonal = file belongs to the column of the same name."""
import warnings; warnings.filterwarnings("ignore")
import sys, json, gzip, pandas as pd, numpy as np
from scipy.stats import spearmanr
ROOT = "<project>/"; X = ROOT + "external/verification/x1_sex_second_check/"
K = 31; comp = str.maketrans("ACGT", "TGCA")
def canon(s):
    r = s.translate(comp)[::-1]; return s if s < r else r
fp = json.load(open(X + "markers/fingerprint_719.json"))
own = {}
for g, d in fp.items():
    s = d["seq"].upper()
    for i in range(len(s) - K + 1):
        if "N" in s[i:i + K]: continue
        own.setdefault(canon(s[i:i + K]), set()).add(g)
idx = {k: next(iter(v)) for k, v in own.items() if len(v) == 1}
samples = [10, 11, 12, 15, 16, 17, 18, 19, 20, 22, 23, 24]
raw = {}
for s in samples:
    fh = gzip.open(f"{X}raw_cache/719_s{s}_0.gz", "rt"); cnt = dict.fromkeys(fp, 0); n = 0
    try:
        while True:
            h = fh.readline(); q = fh.readline().strip().upper(); fh.readline(); z = fh.readline()
            if not z: break
            n += 1; hit = {idx.get(canon(q[i:i + K])) for i in range(0, len(q) - K + 1, 2)}; hit.discard(None)
            for g in hit: cnt[g] += 1
    except Exception: pass
    raw[s] = pd.Series(cnt) / n * 1e6
raw = pd.DataFrame(raw)
c = pd.read_csv(ROOT + "data/OSD-719/GLDS-641_rna_seq_RSEM_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)
cpm = (c / c.sum() * 1e6).loc[list(fp)]; cpm.columns = [int(x) for x in cpm.columns]
M = pd.DataFrame({col: [spearmanr(raw[f], cpm[col]).correlation for f in samples] for col in samples}, index=samples)
M.index.name = "raw file listed for sample"; M.columns.name = "processed column"
pd.set_option("display.width", 200)
print(M.round(2).to_string())
print("\nbest-matching processed column for each raw file:", M.idxmax(axis=1).to_dict())
print("identity (diagonal) vs best:", {s: (round(M.loc[s, s], 2), round(M.loc[s].max(), 2)) for s in samples})
M.round(3).to_csv(ROOT + "research_notes/NASA record verification/x1_sex_second_check/checks/osd719_fingerprint_matrix.tsv", sep="\t")
