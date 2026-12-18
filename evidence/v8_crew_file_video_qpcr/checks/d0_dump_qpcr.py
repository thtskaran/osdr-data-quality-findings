# Dump structure of the two qPCR deposits (xlsx content with .csv name).
import openpyxl, sys, shutil, os
for n,f in [(970,'GLDS-790_RT-PCR_WAT_Ct-values.csv'),(969,'GLDS-789_RT-PCR_BAT_Ct-values.csv')]:
    p=f'<project>/external/verification/v8_crew_file_video_qpcr/d/OSD{n}_'+('WAT' if n==970 else 'BAT')+'.xlsx'
    wb=openpyxl.load_workbook(p,read_only=True,data_only=True)
    for ws in wb.worksheets:
        print('=====',n,f,ws.title,ws.max_row,ws.max_column)
        for i,r in enumerate(ws.iter_rows(values_only=True)):
            if i<14: print(i+1,[x for x in r][:20])
