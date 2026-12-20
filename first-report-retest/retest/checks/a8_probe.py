import openpyxl
f='data/OSD-569/GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx'
wb=openpyxl.load_workbook(f,read_only=True)
print(wb.sheetnames)
for sn in ['I4-RP1','I4-FP1']:
    ws=wb[sn]
    for i,row in enumerate(ws.iter_rows(min_row=1,max_row=8,values_only=True),1):
        print(sn,i,[str(x)[:40] for x in row[:20]])
