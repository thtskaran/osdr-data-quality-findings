"""List sheets, dimensions and the first rows/columns of downloaded spreadsheets (read-only, openpyxl,
no macros or formulas evaluated). Usage: xlsx_headers.py <file.xlsx> [nrows]"""
import sys
import openpyxl
path = sys.argv[1]
nrows = int(sys.argv[2]) if len(sys.argv) > 2 else 4
wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
for ws in wb.worksheets:
    print(f'== sheet "{ws.title}" dims {ws.max_row} x {ws.max_column}')
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        if i >= nrows:
            break
        print('  ', [c for c in row if c is not None][:60])
