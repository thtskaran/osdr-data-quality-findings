"""B010 step 1: inspect OSD-120 image assay table, curation workbook and sample table."""
import sys
import pandas as pd

ROOT = "."
D = f"{ROOT}/data/OSD-120/OSD-120_metadata_OSD-120-ISA"
a = pd.read_csv(f"{D}/a_OSD-120_image-analysis_photography_cara.txt", sep="\t", dtype=str)
print("image assay rows", len(a))
cols = [c for c in a.columns if c.startswith(("Sample Name", "Parameter Value[Date", "Comment[Source]", "Parameter Value[Raw"))]
print(cols)
s = pd.read_csv(f"{D}/s_OSD-120.txt", sep="\t", dtype=str)
print("sample table rows", len(s))
print(list(s.columns))
print(s.head(3).T.to_string())

x = pd.ExcelFile(f"{ROOT}/data/OSD-120/OSD-120_sup_images_correlated-08-June-2023.xlsx")
print("sheets", x.sheet_names)
for sh in x.sheet_names:
    df = x.parse(sh, dtype=str, header=None)
    print("== sheet", sh, df.shape)
    print(df.head(12).to_string())
