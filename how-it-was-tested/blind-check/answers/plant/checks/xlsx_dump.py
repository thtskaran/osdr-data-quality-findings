"""Dump every sheet of one or more xlsx files to tab-separated text (all cells as strings, no header inference).
Usage: xlsx_dump.py OUTDIR file1.xlsx [file2.xlsx ...]"""
import os
import sys
import pandas as pd

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for path in sys.argv[2:]:
    base = os.path.splitext(os.path.basename(path))[0]
    x = pd.ExcelFile(path)
    for i, sh in enumerate(x.sheet_names):
        df = x.parse(sh, dtype=str, header=None)
        fn = os.path.join(out, f"{base}__sheet{i+1}.tsv")
        df.to_csv(fn, sep="\t", index=False, header=False)
        print(base, i + 1, repr(sh), df.shape, "->", fn)
