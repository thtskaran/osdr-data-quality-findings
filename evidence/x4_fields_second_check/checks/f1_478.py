import sys,glob
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
import pandas as pd, openpyxl
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
fn,df=read(478,'s')[0]
df['animal']=df['Source Name']; df['tp']=df['Sample Name'].str.extract(r'_(Pre|Post)')[0] if df['Sample Name'].str.contains('Pre').any() else ''
print(len(df)); print(df['Factor Value[Time]'].value_counts().to_dict())
r=df.groupby('animal')['Comment[RFID]'].apply(lambda s: sorted(set(s)))
print(r.to_string())
print(df[['Source Name','Sample Name','Comment[RFID]','Factor Value[Time]','Factor Value[Spaceflight]']].query("`Source Name`=='F4'").to_string())
# which RFIDs shared by different animals?
g=df.groupby('Comment[RFID]')['animal'].apply(lambda s: sorted(set(s)))
print(g[g.apply(len)>1])
a=read(478,'a')[0][1]
print(a.columns.tolist()[:20]); print(a.head(3).T.head(30))
# xlsx
for f in glob.glob(ROOT+'/data/OSD-478/*.xlsx'):
    wb=openpyxl.load_workbook(f,read_only=True,data_only=True)
    print(f, wb.sheetnames)
    for ws in wb.worksheets[:3]:
        rows=list(ws.iter_rows(values_only=True))
        print(ws.title,len(rows)); 
        for r_ in rows[:3]: print(r_[:14])
