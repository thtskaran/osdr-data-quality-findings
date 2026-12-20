"""G3: inspect why the recomputed group mean differs from NASA's Group.Mean column on some genes."""
import numpy as np
import pandas as pd
ROOT = "data/OSD-565/"
norm = pd.read_csv(ROOT + "GLDS-558_rna_seq_Normalized_Counts.csv", index_col=0)
g1 = "(Plant Roots & Treatment 1 & Not Applicable)"
g2 = "(Plant Roots & Treatment 2 & Not Applicable)"
TC = ["GSM6604838", "GSM6604839", "GSM6604840"]
REPRO = [f"GSM66048{i}" for i in range(65, 77)]
ALL15 = TC + REPRO
T2 = ["GSM6604844", "GSM6604845", "GSM6604846"]
d = pd.read_csv(ROOT + "GLDS-558_rna_seq_differential_expression.csv",
                usecols=["TAIR", f"Group.Mean_{g1}", f"Group.Mean_{g2}"] + ALL15 + T2, index_col="TAIR")
n = norm.loc[d.index]
print("DGE-table sample columns equal the normalized-count table? max abs diff:",
      float(np.nanmax(np.abs(d[ALL15 + T2].values - n[ALL15 + T2].values))))
for label, s, col in (("T1 all 15", ALL15, g1), ("T1 time-course 3", TC, g1), ("T1 repro 12", REPRO, g1), ("T2", T2, g2)):
    mine = n[s].mean(axis=1)
    theirs = d[f"Group.Mean_{col}"]
    diff = (mine - theirs).abs()
    relv = diff / theirs.abs().clip(lower=1e-9)
    bad = relv[relv > 1e-6]
    print(f"{label}: genes compared {len(relv)}; genes with rel diff > 1e-6: {len(bad)}; "
          f"median rel diff {relv.median():.3g}")
    if len(bad):
        ex = bad.index[:5]
        print(pd.DataFrame({"mine": mine[ex], "NASA": theirs[ex]}).to_string())
    # restrict to genes where NASA mean is > 1
    m = theirs > 1
    print(f"   on genes with NASA mean > 1 ({m.sum()}): max rel diff {relv[m].max():.3g}, median {relv[m].median():.3g}")
