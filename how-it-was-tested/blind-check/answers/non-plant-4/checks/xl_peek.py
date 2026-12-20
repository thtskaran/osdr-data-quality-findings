import sys,openpyxl
f=sys.argv[1]; nrows=int(sys.argv[2]) if len(sys.argv)>2 else 6; ncols=int(sys.argv[3]) if len(sys.argv)>3 else 12
wb=openpyxl.load_workbook(f,read_only=True,data_only=True)
for ws in wb.worksheets:
    print("SHEET",ws.title,ws.max_row,ws.max_column)
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i>=nrows: break
        print([str(x)[:30] if x is not None else '' for x in r[:ncols]])
