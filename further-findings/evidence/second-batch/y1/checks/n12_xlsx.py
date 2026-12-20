import pandas as pd
d='data/OSD-702/'
for f in ['LSDS-99_Atomic_Force_Microscopy_Fibril Slide Metadata.xlsx','LSDS-99_Atomic_Force_Microscopy_Vial Naming.xlsx','LSDS-99_Atomic_Force_Microscopy_Master Data Sheet.xlsx']:
    x=pd.read_excel(d+f,sheet_name=None,header=None)
    for k,v in x.items():
        print('=====',f,'| sheet',k,v.shape)
        print(v.head(60).to_string(max_colwidth=60,max_cols=14))
