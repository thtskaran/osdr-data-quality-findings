import sys,openpyxl
ROOT='<project>'
f=sys.argv[1]; sheets=sys.argv[2].split(',')
wb=openpyxl.load_workbook(f'{ROOT}/data/OSD-569/{f}',read_only=True,data_only=True)
for s in sheets:
    ws=wb[s]; print('-----',f[:30],s)
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i in (3,4,5): print(i,[x for x in r if x is not None])
        if 6<=i<=9: print(i,list(r))
        if i==10: print(10,list(r)); break
