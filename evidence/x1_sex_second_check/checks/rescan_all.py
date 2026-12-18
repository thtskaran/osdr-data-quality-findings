"""Re-scan every cached partial raw FASTQ with the blacklisted marker k-mer sets (Xist k-mers seen in reads of certain males removed; Y k-mers seen
in reads of certain females removed). Files used to BUILD the blacklists are marked 'bl_source'. Output: rescan_all.tsv"""
import warnings; warnings.filterwarnings("ignore")
import sys, glob, os, gzip, pandas as pd
sys.path.insert(0, "<project>/research_notes/NASA record verification/x1_sex_second_check/checks")
from kmer_scan import build, canon, K
X = "<project>/external/verification/x1_sex_second_check/"
src = {"719_s22", "719_s23", "719_s24", "566_s9", "719_s10", "719_s11", "719_s12", "566_s2", "516_s367471", "516_s367474"}
sets = {}
for sp in ("mouse", "human"):
    bl = set(open(f"{X}markers/bl_{sp}.txt").read().split())
    sets[sp] = build(f"{X}markers/markers_{sp}.json", bl)
rows = []
PAT = sys.argv[1] if len(sys.argv) > 1 else "*"
OUT = sys.argv[2] if len(sys.argv) > 2 else "rescan_all.tsv"
for f in sorted(glob.glob(X + f"raw_cache/{PAT}.gz")):
    lab = os.path.basename(f)[:-5]
    if lab.endswith("_0"): lab = lab[:-2]
    sp = "human" if lab.startswith(("516", "539")) else "mouse"
    m, idx = sets[sp]; cnt = {g: 0 for g in m if m[g]["role"] == "Y"}; xc = 0; n = 0
    xg = next(g for g in m if m[g]["role"] == "X")
    fh = gzip.open(f, "rt")
    try:
        while True:
            h = fh.readline(); s = fh.readline().strip().upper(); fh.readline(); q = fh.readline()
            if not q: break
            n += 1; hit = set()
            for i in range(len(s) - K + 1):
                g = idx.get(canon(s[i:i + K]))
                if g: hit.add(g)
            if xg in hit: xc += 1
            for g in hit:
                if g in cnt: cnt[g] += 1
    except Exception: pass
    rows.append(dict(label=lab, species=sp, reads=n, X_reads=xc, Y_reads_sum=sum(cnt.values()), X_per_M=round(1e6 * xc / max(n, 1)), Y_per_M=round(1e6 * sum(cnt.values()) / max(n, 1)), bl_source=lab in src))
d = pd.DataFrame(rows); d.to_csv("<project>/research_notes/NASA record verification/x1_sex_second_check/checks/" + OUT, sep="\t", index=False)
pd.set_option("display.width", 200); print(d.to_string(index=False))
