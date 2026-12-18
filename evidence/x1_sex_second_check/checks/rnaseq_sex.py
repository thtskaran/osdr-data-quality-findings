"""Sex markers from a GeneLab unnormalised count table (rows = Ensembl gene ids, columns = samples).
Usage: rnaseq_sex.py <species mouse|human> <counts.csv> [out.tsv]
Per sample: library size, XIST/Xist CPM, summed CPM of Y genes (excluding PAR-prone/ambiguous ones), n Y genes with >=1 count,
log2 ratio. Prints a table."""
import sys, json, pandas as pd, numpy as np
sp, f = sys.argv[1], sys.argv[2]
M = json.load(open(f"<project>/external/verification/x1_sex_second_check/markers/markers_{sp}.json"))
Xg = {d["gene_id"]: g for g, d in M.items() if d["role"] == "X"}
Yg = {d["gene_id"]: g for g, d in M.items() if d["role"] == "Y"}
want = set(Xg) | set(Yg)
rows = []
tot = None
for ch in pd.read_csv(f, index_col=0, chunksize=5000):
    ch.index = ch.index.astype(str).str.replace(r"\..*$", "", regex=True)
    tot = ch.sum() if tot is None else tot + ch.sum()
    rows.append(ch.loc[ch.index.isin(want)])
sub = pd.concat(rows)
cpm = sub / tot * 1e6
out = pd.DataFrame({"libsize": tot.astype(int)})
for gid, g in Xg.items():
    out[g + "_cpm"] = cpm.loc[gid] if gid in cpm.index else np.nan
ys = [gid for gid in Yg if gid in cpm.index]
out["Y_cpm_sum"] = cpm.loc[ys].sum()
out["Y_genes_detected"] = (sub.loc[ys] >= 1).sum()
out["Y_counts_sum"] = sub.loc[ys].sum()
for gid in ys: out[Yg[gid] + "_n"] = sub.loc[gid]
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 500)
print(out.round(2))
if len(sys.argv) > 3: out.round(3).to_csv(sys.argv[3], sep="\t")
