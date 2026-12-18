import pandas as pd, openpyxl, re
pd.set_option('display.width',250); pd.set_option('display.max_rows',400); pd.set_option('display.max_columns',30)
for f in ['data/OSD-478/LSDS-34_Gait_Left_Fore_GOOD_RAW_with_RFIDs.xlsx','data/OSD-478/LSDS-34_Gait_Left_Hind_GOOD_RAW_with_RFIDs.xlsx','data/OSD-583/LSDS-16_tonometry_mao_IOPsubmitted_results.xlsx']:
    wb=openpyxl.load_workbook(f,read_only=True,data_only=True)
    print('\n#####',f,wb.sheetnames)
    for ws in wb.worksheets:
        rows=list(ws.iter_rows(values_only=True))
        print('sheet',ws.title,len(rows),'rows; first rows:')
        for r in rows[:4]: print(r[:14])
        # find cells with 2C38/2C39/455/0455
        for i,r in enumerate(rows):
            for j,v in enumerate(r):
                if v is not None and re.fullmatch(r'\s*(2C38|2C39|0?455)\s*',str(v)): print('  HIT',ws.title,i+1,j+1,repr(v),[x for x in r[:8]])
