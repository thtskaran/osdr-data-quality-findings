import sys,io,zipfile,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd, openpyxl
pd.set_option('display.width',300); pd.set_option('display.max_columns',30)
f=ROOT+'/data/OSD-970/GLDS-790_RT-PCR_WAT_Ct-values.csv'
print('magic bytes',open(f,'rb').read(4), 'is_zipfile',zipfile.is_zipfile(f))
import shutil,tempfile,os
tmp=tempfile.mkdtemp(); f2=os.path.join(tmp,'copy.xlsx'); shutil.copy(f,f2)
wb=openpyxl.load_workbook(f2,read_only=True,data_only=True)
print(wb.sheetnames)
ws=wb.worksheets[0]
rows=list(ws.iter_rows(values_only=True))
print(len(rows),rows[0][:12])
for r in rows[1:4]: print(r[:12])
df=pd.DataFrame(rows[1:],columns=rows[0])
print(df.columns.tolist()[:8])
for c in df.columns[:4]:
    print(c, sorted(set(map(str,df[c])))[:60])
g=pd.read_csv(ROOT+'/data/OSD-969/GLDS-789_RT-PCR_BAT_Ct-values.csv',encoding='utf-8-sig')
print(g.shape,g.columns.tolist()[:8]); print(g.head(3))
