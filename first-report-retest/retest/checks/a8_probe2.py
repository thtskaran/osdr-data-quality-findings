import openpyxl
f='data/OSD-569/GLDS-561_long-readRNAseq_Direct_RNA_seq_Gene_Expression_Processed.xlsx'
wb=openpyxl.load_workbook(f,read_only=True)
for sn in ['I4-RP1','I4-FP1']:
    ws=wb[sn]
    for i,row in enumerate(ws.iter_rows(min_row=6,max_row=12,values_only=True),6):
        print(sn,i,[('' if x is None else str(x)[:22]) for x in row[:36]])
    print(sn,'dims',ws.max_row,ws.max_column)
