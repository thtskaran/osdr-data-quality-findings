import openpyxl, sys
wb=openpyxl.load_workbook('downloads/GSE268755_rnaseq.xlsx',read_only=True)
for ws in wb.worksheets:
    print('SHEET',ws.title,ws.max_row,ws.max_column)
    for i,row in enumerate(ws.iter_rows(values_only=True)):
        print([str(c)[:30] for c in row[:40]])
        if i>=2: break
