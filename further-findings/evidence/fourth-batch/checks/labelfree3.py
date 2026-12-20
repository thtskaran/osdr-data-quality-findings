import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labelfree1_lib import load
print("== OSD-61: Ptn (pleiotrophin, the transgene) in NASA's normalized expression, columns named as NASA names them")
fn, df, samp = load(61, "*normalized_expression_probeset_GL*.csv", genes=["Ptn","Mdk","Krt14","Krt5","Gapdh","Actb"])
print(fn)
for g in ["Ptn","Mdk","Krt14","Gapdh"]:
    r = df[df["SYMBOL"] == g]
    for i in range(len(r)):
        print(g, "probe%d" % i, " | ".join("%s=%.2f" % (c.replace("Mmus_C57-10J_SKN_",""), float(r.iloc[i][c])) for c in samp))
print("== OSD-29: osteogenic markers by column")
fn, df, samp = load(29, "*normalized_expression_probeset_GL*.csv", genes=["Bglap","Bglap2","Ibsp","Alpl","Sp7","Dmp1","Spp1","Col1a1","Runx2","Phex"])
print(fn)
for g in ["Bglap","Bglap2","Ibsp","Alpl","Sp7","Dmp1","Spp1","Col1a1","Phex"]:
    r = df[df["SYMBOL"] == g]
    for i in range(len(r)):
        print(g, "probe%d" % i, " | ".join("%s=%.2f" % (c.replace("Mmus_C57-6CR_BMSC_",""), float(r.iloc[i][c])) for c in samp))
