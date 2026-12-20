"""OSD-565: compare NASA's contrasts of Treatment 1 against Treatments 2-4 with the paper's counts (Haveman et al.
2022, Life 12:1871, PMC9693084: roots Q2R, Q3R, Q4R vs Q1R = 123, 183, 240 DEGs; leaves Q2L, Q3L, Q4L vs Q1L = 114,
36, 38; threshold |log2 fold change| > 1 and p <= 0.05, DESeq2). Leaves are the internal control: NASA's leaf
Treatment 1 group holds only the paper's Q1 leaves, its root Treatment 1 group holds Q1R plus the 12 KFT A-D roots.
Counts are given with |Log2fc| > 1 and (a) Adj.p.value <= 0.05, (b) P.value <= 0.05.
Then: which samples drive NASA's root fold changes? For T1 v T2, T1 v T3, T1 v T4 (roots), Pearson r of NASA's
Log2fc with (i) mean log2 of Q1R only minus the comparison group, (ii) mean log2 of KFT A-D only minus the comparison
group (normalised counts + 1, genes with mean >= 10). Sign convention is read from the data (r may be negative).
python3 p11_osd565_paper_compare.py <data/OSD-565 dir>"""
import sys, os
import numpy as np, pandas as pd

d = sys.argv[1]
de_path = os.path.join(d, "GLDS-558_rna_seq_differential_expression.csv")
hdr = pd.read_csv(de_path, nrows=0).columns
want = []
pairs = []
for org in ("Leaves", "Roots"):
    for t in (2, 3, 4):
        c = f"(Plant {org} & Treatment 1 & Not Applicable)v(Plant {org} & Treatment {t} & Not Applicable)"
        pairs.append((org, t, c))
        want += [f"Log2fc_{c}", f"P.value_{c}", f"Adj.p.value_{c}"]
first = hdr[0]
de = pd.read_csv(de_path, usecols=[first] + want, index_col=0)
paper = {("Roots", 2): 123, ("Roots", 3): 183, ("Roots", 4): 240, ("Leaves", 2): 114, ("Leaves", 3): 36, ("Leaves", 4): 38}
print("organ  T1 v Tn   paper  NASA(|lfc|>1 & adj<=0.05)  NASA(|lfc|>1 & p<=0.05)  ratio(adj)/paper")
for org, t, c in pairs:
    lfc = de[f"Log2fc_{c}"].abs() > 1
    a = int((lfc & (de[f"Adj.p.value_{c}"] <= 0.05)).sum())
    p = int((lfc & (de[f"P.value_{c}"] <= 0.05)).sum())
    print(f"{org:6s} T1 v T{t}   {paper[(org,t)]:5d}  {a:10d}  {p:10d}  {a/paper[(org,t)]:6.1f}")

nc = pd.read_csv(os.path.join(d, "GLDS-558_rna_seq_Normalized_Counts.csv"), index_col=0)
q1r = ["GSM6604838", "GSM6604839", "GSM6604840"]
kft = [f"GSM66048{n}" for n in range(65, 77)]
grp = {2: ["GSM6604844", "GSM6604845", "GSM6604846"], 3: ["GSM6604850", "GSM6604851", "GSM6604852"],
       4: ["GSM6604856", "GSM6604857", "GSM6604858"]}
lg = np.log2(nc + 1)
keep = nc[q1r + kft + sum(grp.values(), [])].mean(axis=1) >= 10
print("\nroots: correlation of NASA Log2fc (T1 v Tn) with Q1R-only and KFT A-D-only mean differences")
for t in (2, 3, 4):
    c = f"(Plant Roots & Treatment 1 & Not Applicable)v(Plant Roots & Treatment {t} & Not Applicable)"
    g = [x for x in de.index if x in lg.index and keep.get(x, False)]
    nasa = de.loc[g, f"Log2fc_{c}"]
    only_q1 = lg.loc[g, q1r].mean(axis=1) - lg.loc[g, grp[t]].mean(axis=1)
    only_kft = lg.loc[g, kft].mean(axis=1) - lg.loc[g, grp[t]].mean(axis=1)
    ok = nasa.notna()
    r1 = np.corrcoef(nasa[ok], only_q1[ok])[0, 1]
    r2 = np.corrcoef(nasa[ok], only_kft[ok])[0, 1]
    print(f"T1 v T{t}: genes {int(ok.sum())}; r(NASA, Q1R only) = {r1:+.3f}; r(NASA, KFT A-D only) = {r2:+.3f}")
