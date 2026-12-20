import sys, openpyxl
for p in sys.argv[1:]:
    wb=openpyxl.load_workbook(p,data_only=True)
    for ws in wb:
        print("=====",p,ws.title,ws.dimensions)
        for row in ws.iter_rows():
            vals=[(c.coordinate,c.value) for c in row if c.value is not None]
            if vals: print(" | ".join(f"{k}={v}" for k,v in vals))
            for c in row:
                if c.comment: print("   COMMENT",c.coordinate,c.comment.text.replace("\n"," "))
