"""G3: which samples the depositor's own result tables use (GEO GSE214377 supplementary workbooks, downloaded
2026-12-19 into downloads, read as data with openpyxl in read-only mode)."""
import openpyxl
import numpy as np
import pandas as pd
D = "downloads/"
NORM = "data/OSD-565/GLDS-558_rna_seq_Normalized_Counts.csv"
for f in ("GSE214377_Q1R_Q2R_RNAseq_results.xlsx", "GSE214377_Q1P_Q1A_RNAseq_results.xlsx"):
    wb = openpyxl.load_workbook(D + f, read_only=True, data_only=True)
    print("==", f, "sheets:", wb.sheetnames)
    for ws in wb.worksheets:
        rows = []
        for i, r in enumerate(ws.iter_rows(values_only=True)):
            rows.append(r)
            if i >= 3:
                break
        for r in rows:
            print("   ", [c for c in r if c is not None][:40])
        n = ws.max_row
        print("    rows:", n)
    wb.close()

# Count the depositor's significant genes (their thresholds: |log2FC| >= 1 and p <= 0.05 per the paper) if the
# columns can be found, for comparison with NASA's Roots T1 vs T2 contrast.
wb = openpyxl.load_workbook(D + "GSE214377_Q1R_Q2R_RNAseq_results.xlsx", read_only=True, data_only=True)
ws = wb.worksheets[0]
it = ws.iter_rows(values_only=True)
hdr = [str(c) if c is not None else "" for c in next(it)]
df = pd.DataFrame([r[:len(hdr)] for r in it], columns=hdr)
wb.close()
print("\nQ1R_Q2R columns:", hdr)
lfc = next((c for c in hdr if "log2" in c.lower() and "fold" in c.lower()), None)
pc = next((c for c in hdr if c.lower() in ("pvalue", "p-value", "p.value", "pval")), None)
pa = next((c for c in hdr if "padj" in c.lower() or "adj" in c.lower()), None)
print("using:", lfc, pc, pa)
if lfc and pc:
    x = pd.to_numeric(df[lfc], errors="coerce"); p = pd.to_numeric(df[pc], errors="coerce")
    print(f"depositor Q1R vs Q2R: |log2FC|>=1 & p<=0.05: {int(((x.abs() >= 1) & (p <= 0.05)).sum())}")
    if pa:
        q = pd.to_numeric(df[pa], errors="coerce")
        print(f"depositor Q1R vs Q2R: padj<0.05: {int((q < 0.05).sum())}; |log2FC|>=1 & padj<0.05: "
              f"{int(((x.abs() >= 1) & (q < 0.05)).sum())}")
