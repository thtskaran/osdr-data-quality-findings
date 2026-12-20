"""G3 (OSD-565): membership of NASA's Roots Treatment 1 group, the set-difference test, and the effect on
NASA's contrasts. Follows checks/G3_preregistration.md.

Inputs (NASA files, local copy; same sizes as the live file list of 2026-12-19):
  data/OSD-565/GLDS-558_rna_seq_Normalized_Counts.csv
  data/OSD-565/GLDS-558_rna_seq_differential_expression.csv (read with usecols)
  data/OSD-565/GLDS-558_rna_seq_SampleTable.csv
"""
import itertools
import numpy as np
import pandas as pd
from scipy import stats

ROOT = "data/OSD-565/"
norm = pd.read_csv(ROOT + "GLDS-558_rna_seq_Normalized_Counts.csv", index_col=0)
st = pd.read_csv(ROOT + "GLDS-558_rna_seq_SampleTable.csv", index_col=0)

TC = ["GSM6604838", "GSM6604839", "GSM6604840"]                     # Q1 time-course tube, roots
TUBES = {"Q1(time course)": TC,
         "Q1A": ["GSM6604865", "GSM6604866", "GSM6604867"],
         "Q1B": ["GSM6604868", "GSM6604869", "GSM6604870"],
         "Q1C": ["GSM6604871", "GSM6604872", "GSM6604873"],
         "Q1D": ["GSM6604874", "GSM6604875", "GSM6604876"]}
REPRO = sum([TUBES[k] for k in ("Q1A", "Q1B", "Q1C", "Q1D")], [])
ALL15 = TC + REPRO
R = {2: ["GSM6604844", "GSM6604845", "GSM6604846"], 3: ["GSM6604850", "GSM6604851", "GSM6604852"],
     4: ["GSM6604856", "GSM6604857", "GSM6604858"], 5: ["GSM6604862", "GSM6604863", "GSM6604864"],
     6: ["GSM6604877", "GSM6604878", "GSM6604879"]}

print("SampleTable: samples in 'Plant.Roots...Treatment.1...Not.Applicable':")
t1 = st.index[st["condition"] == "Plant.Roots...Treatment.1...Not.Applicable"].tolist()
print("  ", len(t1), t1)
print("   equals time-course 3 + reproducibility 12:", sorted(t1) == sorted(ALL15))

# ---- membership by recomputing NASA's group mean / stdev
g1 = "(Plant Roots & Treatment 1 & Not Applicable)"
g2 = "(Plant Roots & Treatment 2 & Not Applicable)"
cols = ["TAIR", f"Group.Mean_{g1}", f"Group.Stdev_{g1}", f"Group.Mean_{g2}", f"Group.Stdev_{g2}"]
contr = {k: f"(Plant Roots & Treatment 1 & Not Applicable)v(Plant Roots & Treatment {k} & "
            + ("Clinorotated for 4 minutes)" if k == 5 else "Not Applicable)") for k in R}
for k, c in contr.items():
    cols += [f"Log2fc_{c}", f"Adj.p.value_{c}"]
dge = pd.read_csv(ROOT + "GLDS-558_rna_seq_differential_expression.csv", usecols=cols, index_col="TAIR")
common = dge.index.intersection(norm.index)
print(f"\nDGE genes: {len(dge)}; normalized-count genes: {len(norm)}; shared: {len(common)}")
n = norm.loc[common]
d = dge.loc[common]

def rel(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    m = np.isfinite(a) & np.isfinite(b)
    return np.max(np.abs(a[m] - b[m]) / np.maximum(np.abs(b[m]), 1e-9))

print("\nMembership test, Roots Treatment 1 (max relative difference vs NASA's column).")
print("NASA's DGE table carries normalized counts + 1 (checks/G3_mean_debug.out.txt), so the mean is compared as mean + 1;")
print("the standard deviation is unaffected by the offset.")
for name, s in (("all 15", ALL15), ("time-course 3", TC), ("reproducibility 12", REPRO)):
    mm = rel(n[s].mean(axis=1) + 1, d[f"Group.Mean_{g1}"])
    sd1 = rel(n[s].std(axis=1, ddof=1), d[f"Group.Stdev_{g1}"])
    sd0 = rel(n[s].std(axis=1, ddof=0), d[f"Group.Stdev_{g1}"])
    print(f"  {name:20s} mean: {mm:.3g}   sd(n-1): {sd1:.3g}   sd(n): {sd0:.3g}")
print("Control, Roots Treatment 2 (3 samples):")
print(f"  mean: {rel(n[R[2]].mean(axis=1) + 1, d[f'Group.Mean_{g2}']):.3g}  "
      f"sd(n-1): {rel(n[R[2]].std(axis=1, ddof=1), d[f'Group.Stdev_{g2}']):.3g}  "
      f"sd(n): {rel(n[R[2]].std(axis=1, ddof=0), d[f'Group.Stdev_{g2}']):.3g}")

# ---- set-difference test
L = np.log2(n[ALL15] + 1)
keep = n[ALL15].mean(axis=1) >= 10
L = L[keep]
print(f"\nGenes with mean >= 10 normalized counts over the 15 samples: {keep.sum()}")

def deg(a, b, data):
    x, y = data[a], data[b]
    lfc = x.mean(axis=1) - y.mean(axis=1)
    t, p = stats.ttest_ind(x, y, axis=1, equal_var=False)
    p = np.nan_to_num(p, nan=1.0)
    return int(((np.abs(lfc) >= 1) & (p <= 0.01)).sum()), lfc

rows = []
for (a, sa), (b, sb) in itertools.combinations(TUBES.items(), 2):
    D, lfc = deg(sa, sb, L)
    C = float(np.sqrt(((L[sa].mean(axis=1) - L[sb].mean(axis=1)) ** 2).sum()))
    kind = "between-set" if "Q1(time course)" in (a, b) else "within-set"
    rows.append((a, b, kind, D, C))
res = pd.DataFrame(rows, columns=["tube1", "tube2", "kind", "D_genes_|lfc|>=1_p<=0.01", "C_centroid_dist"])
print("\nPairwise tube comparisons:")
print(res.to_string(index=False))
for col in ("D_genes_|lfc|>=1_p<=0.01", "C_centroid_dist"):
    btw = res.loc[res.kind == "between-set", col]
    wtn = res.loc[res.kind == "within-set", col]
    print(f"{col}: between-set min {btw.min():.3g} median {btw.median():.3g}; within-set max {wtn.max():.3g} "
          f"median {wtn.median():.3g}; ratio of medians {btw.median() / wtn.median():.3g}; "
          f"decision rule met (all 4 between > max within): {bool(btw.min() > wtn.max())}")
# per-tube mean distance to the other four, to see which tube is most distinct
print("\nMean centroid distance of each tube to the other four:")
for t in TUBES:
    v = res.loc[(res.tube1 == t) | (res.tube2 == t), "C_centroid_dist"].mean()
    print(f"  {t:16s} {v:.2f}")

# PCA of the 15 samples
X = (L.T - L.T.mean(axis=0)).values
U, S, Vt = np.linalg.svd(X, full_matrices=False)
pcs = U * S
var = S ** 2 / (S ** 2).sum()
print(f"\nPCA of 15 root T1 samples (log2, filtered): variance explained PC1 {var[0]:.3f}, PC2 {var[1]:.3f}, PC3 {var[2]:.3f}")
lab = {s: t for t, ss in TUBES.items() for s in ss}
for i, s in enumerate(ALL15):
    print(f"  {s} {lab[s]:16s} PC1 {pcs[i, 0]:8.2f} PC2 {pcs[i, 1]:8.2f} PC3 {pcs[i, 2]:8.2f}")
# sample-level: correlation-based nearest neighbour
cor = np.corrcoef(L.T.values)
print("\nMean Pearson r (log2) of each time-course sample to: other time-course samples / reproducibility samples")
for i, s in enumerate(ALL15[:3]):
    same = [cor[i, j] for j in range(3) if j != i]
    other = [cor[i, j] for j in range(3, 15)]
    print(f"  {s}: {np.mean(same):.4f} / {np.mean(other):.4f}")
w_same, w_other = [], []
for t in ("Q1A", "Q1B", "Q1C", "Q1D"):
    idx = [ALL15.index(s) for s in TUBES[t]]
    oth = [j for j in range(3, 15) if j not in idx]
    for i in idx:
        w_same += [cor[i, j] for j in idx if j != i]
        w_other += [cor[i, j] for j in oth]
print(f"  reproducibility samples: same tube {np.mean(w_same):.4f} / other KFT tubes {np.mean(w_other):.4f}")

# ---- consequences for NASA's contrasts (my method, both references)
print("\nRoots T1 vs Tk: my method (|lfc|>=1, Welch p<=0.01, genes mean>=10 over the samples involved)")
print("  k  ref=pooled15  ref=time-course3  ref=reproducibility12  r(myPooledLFC, NASA Log2fc)  "
      "r(myTC3LFC, NASA Log2fc)  NASA_adjp<0.05")
for k, s in R.items():
    sub = ALL15 + s
    Lk = np.log2(n[sub] + 1)[n[sub].mean(axis=1) >= 10]
    Dp, lp = deg(ALL15, s, Lk)
    Dt, lt = deg(TC, s, Lk)
    Dr, lr = deg(REPRO, s, Lk)
    nl = d.loc[Lk.index, f"Log2fc_{contr[k]}"]
    m = nl.notna()
    rp = np.corrcoef(lp[m], nl[m])[0, 1]
    rt = np.corrcoef(lt[m], nl[m])[0, 1]
    nasa = int((d[f"Adj.p.value_{contr[k]}"] < 0.05).sum())
    print(f"  {k}  {Dp:12d}  {Dt:16d}  {Dr:21d}  {rp:27.3f}  {rt:24.3f}  {nasa:14d}")
    # overlap between DEG sets
    sigp = set(Lk.index[(np.abs(lp) >= 1) & (np.nan_to_num(stats.ttest_ind(Lk[ALL15], Lk[s], axis=1, equal_var=False)[1], nan=1) <= 0.01)])
    sigt = set(Lk.index[(np.abs(lt) >= 1) & (np.nan_to_num(stats.ttest_ind(Lk[TC], Lk[s], axis=1, equal_var=False)[1], nan=1) <= 0.01)])
    print(f"      overlap pooled vs time-course reference: {len(sigp & sigt)} shared, {len(sigp - sigt)} only pooled, "
          f"{len(sigt - sigp)} only time-course")
