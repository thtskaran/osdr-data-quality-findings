import sys, os, glob, re, csv, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labelfree1_lib import load
def show(df, genes, samp, groups=None, fmt="%.1f"):
    for g in genes:
        r = df[df["SYMBOL"] == g]
        if len(r) == 0: print(g, "absent"); continue
        r = r.iloc[r[samp].astype(float).sum(axis=1).values.argmax()] if len(r) > 1 else r.iloc[0]
        print(g, " ".join("%s=%s" % (c[-24:], fmt % float(r[c])) for c in samp))
print("== OSD-900: Cdkn1a (p21) by genotype (normalized counts)")
fn, df, samp = load(900, "*differential_expression_GL*.csv", genes=["Cdkn1a", "Xist", "Ddx3y"])
r = df[df["SYMBOL"] == "Cdkn1a"].iloc[0]
rows = []
for c in samp:
    m = re.search(r"_(VIV|BSL|FLT|GC)_(WT|KO)_", c)
    rows.append((c, m.group(2) if m else "?", float(r[c])))
d = pd.DataFrame(rows, columns=["sample", "label", "Cdkn1a"])
print(d.groupby("label")["Cdkn1a"].describe()[["count", "min", "50%", "max"]].round(1).to_string())
print(d[d["sample"].str.contains("VIV")].to_string(index=False))
print("== OSD-719: sex (Xist, Y genes) per column; ISA sex vs runsheet and assay attachment")
fn, df, samp = load(719, "*differential_expression_GL*.csv", genes=["Xist", "Ddx3y", "Uty", "Kdm5d", "Eif2s3y"])
print(fn, samp)
x = df[df["SYMBOL"] == "Xist"].iloc[0]
y = df[df["SYMBOL"].isin(["Ddx3y", "Uty", "Kdm5d", "Eif2s3y"])][samp].astype(float).sum(axis=0)
for c in samp: print(c, "Xist=%.1f Ygenes=%.1f" % (float(x[c]), y[c]))
