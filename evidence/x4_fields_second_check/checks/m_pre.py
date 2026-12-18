import sys,openpyxl
ROOT='<project>'
f=sys.argv[1]; sheets=sys.argv[2].split(',')
wb=openpyxl.load_workbook(f'{ROOT}/data/OSD-569/{f}',read_only=True,data_only=True)
for s in sheets:
    ws=wb[s]; print('-----',s)
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        r=[x for x in r if x is not None]
        if i<45 or i<60 and not (r and str(r[0]).startswith('###')): 
            print(i,[str(x)[:70] for x in r[:6]])
        if i>45 and r and not str(r[0]).startswith('###'): 
            if i>52: break
