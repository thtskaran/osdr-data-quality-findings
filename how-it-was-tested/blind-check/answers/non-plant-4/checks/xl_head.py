import sys,zipfile,re
import xml.etree.ElementTree as ET
f=sys.argv[1]; nrows=int(sys.argv[2]); ncols=int(sys.argv[3])
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
z=zipfile.ZipFile(f)
ss=[]
for ev,el in ET.iterparse(z.open('xl/sharedStrings.xml')):
    if el.tag==ns+'si':
        ss.append(''.join(t.text or '' for t in el.iter(ns+'t'))); el.clear()
names=[n for n in z.namelist() if n.startswith('xl/worksheets/sheet')]
print(names)
for nm in names[:1]:
    r=0
    for ev,el in ET.iterparse(z.open(nm)):
        if el.tag==ns+'row':
            cells=[]
            for c in el.findall(ns+'c'):
                v=c.find(ns+'v')
                val=v.text if v is not None else ''
                if c.get('t')=='s' and val!='': val=ss[int(val)]
                cells.append(val[:25])
            print(r,cells[:ncols]); r+=1; el.clear()
            if r>=nrows: break
