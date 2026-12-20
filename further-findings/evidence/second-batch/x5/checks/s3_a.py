import openpyxl
wb=openpyxl.load_workbook("data/OSD-532/GLDS-532_rna-seq_GSE213808_TGB_022_3group_N6_totalcount_quantilenormalized.xlsx",read_only=True,data_only=True)
for ws in wb:
    print(ws.title)
    for i,row in enumerate(ws.iter_rows(values_only=True)):
        print([c for c in row][:60])
        if i>=2: break
