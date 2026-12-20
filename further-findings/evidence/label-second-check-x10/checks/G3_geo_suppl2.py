"""G3: header rows and significant-gene counts in the depositor's result workbooks (GEO GSE214377)."""
import openpyxl
import pandas as pd
D = "downloads/"
for f in ("GSE214377_Q1R_Q2R_RNAseq_results.xlsx", "GSE214377_Q1P_Q1A_RNAseq_results.xlsx"):
    wb = openpyxl.load_workbook(D + f, read_only=True, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    h = next(i for i, r in enumerate(rows[:20]) if any(isinstance(c, str) and "log2" in c.lower() for c in r))
    hdr = [str(c) if c is not None else f"col{j}" for j, c in enumerate(rows[h])]
    print("==", f, "header row", h + 1)
    print("   columns:", hdr)
    df = pd.DataFrame(rows[h + 1:], columns=hdr)
    lfc = next(c for c in hdr if "log2" in c.lower())
    pcol = next((c for c in hdr if c.lower() in ("pvalue", "p-value", "p.value", "pval")), None)
    qcol = next((c for c in hdr if "padj" in c.lower()), None)
    x = pd.to_numeric(df[lfc], errors="coerce")
    if qcol:
        q = pd.to_numeric(df[qcol], errors="coerce")
        print(f"   padj<=0.05: {int((q <= 0.05).sum())}; padj<0.05: {int((q < 0.05).sum())}; "
              f"|log2FC|>=1 & padj<=0.05: {int(((x.abs() >= 1) & (q <= 0.05)).sum())}")
    if pcol:
        p = pd.to_numeric(df[pcol], errors="coerce")
        print(f"   |log2FC|>=1 & p<=0.05: {int(((x.abs() >= 1) & (p <= 0.05)).sum())}")
