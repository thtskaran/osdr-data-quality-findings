"""C02: read the authors' GEO supplementary DE tables (copied by NASA as GLDS-217_rna-seq_GSE95586_*.xlsx).
Usage: scripts/pyrun.sh <this> <dir>
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, numpy as np
from markers import LEAF, ROOT, HK
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40)
d = sys.argv[1]
for f in ["GLDS-217_rna-seq_GSE95586_ROOTFT.vs.ROOTGC_diff_exp.xlsx", "GLDS-217_rna-seq_GSE95586_LEAFFT.vs.LEAFGC_diff_exp.xlsx"]:
    x = pd.read_excel(f"{d}/{f}", sheet_name=None, header=None)
    print("=" * 30, f, "sheets:", list(x))
    for s, t in x.items():
        print(f"--- sheet {s}: shape {t.shape}")
        print(t.head(8).to_string())
