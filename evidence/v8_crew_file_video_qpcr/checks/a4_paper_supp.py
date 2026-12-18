import openpyxl
P='<project>/external/verification/v8_crew_file_video_qpcr/paper/'
for f in ['MOESM4.xlsx','MOESM5.xlsx']:
    wb=openpyxl.load_workbook(P+f,read_only=True)
    for ws in wb.worksheets:
        print('=====',f,ws.title,ws.max_row,ws.max_column)
        for i,r in enumerate(ws.iter_rows(values_only=True)):
            if i<(30 if f=='MOESM4.xlsx' else 8): print(r[:14])
