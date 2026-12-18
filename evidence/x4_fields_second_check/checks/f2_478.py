import glob, openpyxl, re
ROOT='<project>'
for f in sorted(glob.glob(ROOT+'/data/OSD-478/*.xlsx')):
    wb=openpyxl.load_workbook(f,read_only=True,data_only=True)
    ws=wb['Sheet1']
    rows=list(ws.iter_rows(values_only=True))
    print(f.split('/')[-1], len(rows))
    cur=None
    for i,r in enumerate(rows[1:],2):
        if r[0] and str(r[0]).strip().startswith(('2C','000')) or (r[0] and '2C3' in str(r[0])):
            print('row',i,r[:8])
    # list all RFIDs with group/ID to count
    ids=[(str(r[0]).strip() if r[0] else None,r[5],r[6]) for r in rows[1:] if r[0]]
    print(len(ids), [x for x in ids if x[0] and str(x[0]).startswith('2C')])
    # check all RFIDs unique
    from collections import Counter
    c=Counter(x[0] for x in ids); print([k for k,v in c.items() if v>1])
    # show rows 14-20
    for i,r in enumerate(rows[1:],2):
        if r[6]==4 and r[5]==1: print('G1 ID4',i,r[:8])
