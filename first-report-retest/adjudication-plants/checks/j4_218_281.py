"""J2-4: identity of the 16 shared libraries of OSD-218 and OSD-281 in NASA's STAR and RSEM unnormalised count tables
(current generation), with exact and tolerant comparisons (settings fixed before the run: ../stated-before-running.md)."""
import numpy as np
import pandas as pd

D = "data/"


def tab(osd, kind):
    return pd.read_csv(f"{D}OSD-{osd}/GLDS-{osd}_rna_seq_{kind}_Unnormalized_Counts_GLbulkRNAseq.csv", index_col=0)


pairs_by_table = {}
for kind in ["STAR", "RSEM"]:
    a, b = tab(218, kind), tab(281, kind)
    g = a.index.intersection(b.index)
    print(f"\n== {kind}: OSD-218 {a.shape}, OSD-281 {b.shape}, shared genes {len(g)}; dtype {a.dtypes.iloc[0]}")
    A, B = a.loc[g], b.loc[g]
    rows = []
    for ca in A.columns:
        eq = {cb: float((A[ca].values == B[cb].values).mean()) for cb in B.columns}
        cb = max(eq, key=eq.get)
        if eq[cb] <= 0.5:
            continue
        d = A[ca].values - B[cb].values
        ad = np.abs(d)
        nz = ad > 0
        rows.append(dict(osd218=ca, osd281=cb, share_equal=round(eq[cb], 5),
                         genes_any_diff=int(nz.sum()), genes_diff_gt_0p5=int((ad > 0.5).sum()), genes_diff_gt_1=int((ad > 1).sum()),
                         total_abs_diff=round(float(ad.sum()), 2), max_abs_diff=round(float(ad.max()), 2),
                         share_of_diffs_le_1=round(float((ad[nz] <= 1).mean()), 3) if nz.any() else None,
                         lib_total=round(float(A[ca].sum()))))
    r = pd.DataFrame(rows).sort_values("genes_any_diff")
    pairs_by_table[kind] = r
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 20)
    print(r.to_string(index=False))
    print(f"   pairs found {len(r)}; identical (0 genes differ) {int((r.genes_any_diff == 0).sum())}; "
          f"identical after rounding to whole counts {int((r.genes_diff_gt_0p5 == 0).sum())}; within 1 count everywhere {int((r.genes_diff_gt_1 == 0).sum())}")

m = pairs_by_table["STAR"].merge(pairs_by_table["RSEM"], on=["osd218", "osd281"], suffixes=("_STAR", "_RSEM"))
print("\nSame pairing in both tables:", len(m) == 16)
print(m[["osd218", "osd281", "genes_any_diff_STAR", "genes_any_diff_RSEM", "max_abs_diff_STAR", "max_abs_diff_RSEM"]].sort_values("genes_any_diff_RSEM").to_string(index=False))

# which of the two tables does NASA's differential expression use? read the sample table / DE file names only
import glob
print("\nOSD-218 processed files with 'differential' or 'Normalized' in the name:")
for f in sorted(glob.glob(f"{D}OSD-218/*GLbulkRNAseq*")):
    n = f.split('/')[-1]
    if "differential" in n or "Normalized" in n or "SampleTable" in n:
        print("  ", n)
