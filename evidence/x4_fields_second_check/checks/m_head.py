import sys,openpyxl
ROOT='<project>'
for f in ['GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx','GLDS-561_directm6Aseq_Direct_RNA_seq_m6A_Processed_Data.xlsx']:
    wb=openpyxl.load_workbook(f'{ROOT}/data/OSD-569/{f}',read_only=True,data_only=True)
    print('=====',f)
    for ws in wb.worksheets:
        it=ws.iter_rows(values_only=True)
        hdr=next(it); print('--',ws.title, 'dims',ws.max_row,ws.max_column)
        print(hdr)
        for _ in range(2): print(next(it))
