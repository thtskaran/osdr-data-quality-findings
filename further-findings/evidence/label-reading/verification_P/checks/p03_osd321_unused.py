"""OSD-321: do the four samples the depositor marked 'not used for further data processing'
(GSM4486051 bzip28 bzip60 flight 5, GSM4486055 bzip28 bzip60 ground 5, GSM4486069 WT flight 5, GSM4486072 WT ground 5)
behave like the other members of their NASA groups, and what does keeping them do to NASA's comparisons?

Decided before looking:
- A sample is an outlier if its correlation with the leave-one-out mean of its own group (log2 normalised counts,
  genes with mean >= 10) is the lowest in its group AND more than 3 median absolute deviations below the group
  median of that statistic; or if it is closer to the centroid of the opposite flight/ground group of its genotype
  than to its own.
- Effect: Welch t-test per gene (log2(x+1)), Benjamini-Hochberg, count q < 0.05 for flight v ground within WT and
  within bzip28 bzip60 using (a) all 5 v 5, (b) the depositor's 4 v 4, (c) every other 4 v 4 obtained by dropping
  one sample from each group. If (b) lies inside the range of (c), keeping the fifth replicates is not special.
- Genotype: normalised counts of bZIP28 (AT3G10800), bZIP60 (AT1G42990), IRE1A (AT2G17520), IRE1B (AT5G24360),
  printed per sample (no threshold claimed; shown so a reader can see the fifth replicates sit with their genotype).
python3 p03_osd321_unused.py <data/OSD-321 dir>"""
import sys, os, itertools
import numpy as np, pandas as pd
from scipy import stats

d = sys.argv[1]
st = pd.read_csv(os.path.join(d, "GLDS-321_rna_seq_SampleTable_GLbulkRNAseq.csv"), index_col=0)
nc = pd.read_csv(os.path.join(d, "GLDS-321_rna_seq_Normalized_Counts_GLbulkRNAseq.csv"), index_col=0)
print("samples in SampleTable:", len(st), " columns in Normalized_Counts:", nc.shape[1], " genes:", nc.shape[0])
assert list(nc.columns) == list(st.index), "column order differs from SampleTable"
grp = st["condition"]
print("\ngroup sizes in NASA's SampleTable:")
print(grp.value_counts().to_string())

unused = ["GSM4486051", "GSM4486055", "GSM4486069", "GSM4486072"]
lg = np.log2(nc + 1)
keep = nc.mean(axis=1) >= 10
lg = lg[keep]
print("\ngenes with mean normalised count >= 10:", int(keep.sum()))

print("\n== correlation with leave-one-out mean of own group (Pearson, log2)")
rows = []
for g, members in grp.groupby(grp):
    m = list(members.index)
    for s in m:
        rest = [x for x in m if x != s]
        r = np.corrcoef(lg[s], lg[rest].mean(axis=1))[0, 1]
        rows.append((g, s, r))
df = pd.DataFrame(rows, columns=["group", "sample", "r_loo"])
for g, sub in df.groupby("group"):
    med = sub.r_loo.median(); mad = (sub.r_loo - med).abs().median()
    for _, row in sub.iterrows():
        flag = ""
        if row["sample"] in unused:
            flag = "  <- marked not used by depositor"
        z = (row.r_loo - med) / mad if mad > 0 else float("nan")
        lowest = row.r_loo == sub.r_loo.min()
        print(f"{g:40s} {row['sample']} r={row.r_loo:.5f} (MADs from group median {z:+.1f}){' lowest' if lowest else ''}{flag}")

print("\n== distance to own-group centroid against the opposite flight/ground group of the same genotype")
for s in unused:
    g = grp[s]
    geno = g.split("...")[1]
    opp = ("Ground.Control..." if g.startswith("Space") else "Space.Flight...") + geno
    own = [x for x in grp.index[grp == g] if x != s]
    other = list(grp.index[grp == opp])
    d_own = np.linalg.norm(lg[s] - lg[own].mean(axis=1))
    d_opp = np.linalg.norm(lg[s] - lg[other].mean(axis=1))
    print(f"{s} {g}: distance to own group (others) {d_own:.1f}; to {opp} {d_opp:.1f}")

print("\n== genotype genes (normalised counts)")
genes = {"bZIP28": "AT3G10800", "bZIP60": "AT1G42990", "IRE1A": "AT2G17520", "IRE1B": "AT5G24360"}
gt = nc.loc[[v for v in genes.values() if v in nc.index]].T
gt.columns = [k for k, v in genes.items() if v in nc.index]
gt.insert(0, "group", grp)
print(gt.round(1).to_string())


def welch_count(a, b):
    t, p = stats.ttest_ind(lg[a], lg[b], axis=1, equal_var=False)
    p = np.nan_to_num(p, nan=1.0)
    q = stats.false_discovery_control(p)
    return int((q < 0.05).sum())


print("\n== flight v ground, Welch t-test, genes at BH q < 0.05")
for geno, f5, g5 in [("Wild.Type", "GSM4486069", "GSM4486072"), ("bzip28.2.bzip60.1", "GSM4486051", "GSM4486055")]:
    F = list(grp.index[grp == "Space.Flight..." + geno]); G = list(grp.index[grp == "Ground.Control..." + geno])
    allc = welch_count(F, G)
    dep = welch_count([x for x in F if x != f5], [x for x in G if x != g5])
    others = []
    for a, b in itertools.product(F, G):
        if a == f5 and b == g5:
            continue
        others.append(welch_count([x for x in F if x != a], [x for x in G if x != b]))
    print(f"{geno}: all {len(F)} v {len(G)}: {allc}; depositor's 4 v 4 (without {f5}, {g5}): {dep}; "
          f"other 24 drop-one-each sets: min {min(others)}, median {int(np.median(others))}, max {max(others)}")
