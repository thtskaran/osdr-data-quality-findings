# Stream each sheet of the workbook to TSV (inline sheet XML parse, low memory).
import sys, re, csv, xml.etree.ElementTree as ET, os
d = sys.argv[1]; out = sys.argv[2]
ns = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
ss=[]
for ev,el in ET.iterparse(d+'/xl/sharedStrings.xml'):
    if el.tag==ns+'si':
        ss.append(''.join(t.text or '' for t in el.iter(ns+'t'))); el.clear()
wb=ET.parse(d+'/xl/workbook.xml').getroot()
names=[s.get('name') for s in wb.iter(ns+'sheet')]
def col(ref):
    m=re.match(r'([A-Z]+)',ref).group(1); n=0
    for c in m: n=n*26+ord(c)-64
    return n-1
os.makedirs(out,exist_ok=True)
for i,nm in [(k,names[k-1]) for k in map(int,sys.argv[3].split(","))]:
    w=csv.writer(open(f'{out}/{nm}.tsv','w',newline=''),delimiter='\t')
    nrows=0
    for ev,el in ET.iterparse(f'{d}/xl/worksheets/sheet{i}.xml'):
        if el.tag==ns+'row':
            row=[]
            for c in el.iter(ns+'c'):
                j=col(c.get('r'))
                while len(row)<j: row.append('')
                t=c.get('t'); v=c.find(ns+'v')
                if v is None:
                    is_=c.find(ns+'is'); val=''.join(x.text or '' for x in is_.iter(ns+'t')) if is_ is not None else ''
                else:
                    val=ss[int(v.text)] if t=='s' else v.text
                row.append(val)
            w.writerow(row); nrows+=1; el.clear()
    print(nm,nrows,flush=True)
