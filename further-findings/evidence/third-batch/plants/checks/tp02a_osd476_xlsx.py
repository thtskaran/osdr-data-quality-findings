"""TP02 part a: read the authors' GEO spreadsheets for GSE188852 (OSD-476): sheet names, headers,
which per-sample columns they hold."""
import openpyxl

G = "downloads/"
for f in ["GSE188852_Ferl_Paul_Lunar-DiffExp-by-Apollo-Site_20211030.xlsx",
          "GSE188852_Ferl_Paul_Lunar-DiffExp-by-Morphology_20211030.xlsx"]:
    wb = openpyxl.load_workbook(G + f, read_only=True, data_only=True)
    print("=====", f)
    for ws in wb.worksheets:
        n = 0
        rows = []
        for r in ws.iter_rows(values_only=True):
            n += 1
            if n <= 4:
                rows.append(r)
        print("--- sheet", repr(ws.title), "rows", n)
        for r in rows:
            print("   ", [x for x in r if x is not None][:60])
