import sys,json,glob,os,re
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from live import *
from isa import isa_files
import pandas as pd
rows=[]
for p in sorted(glob.glob(E+'/meta/[0-9]*.json'),key=lambda p:int(os.path.basename(p)[:-5])):
    n=int(os.path.basename(p)[:-5])
    try: st=load(n)['studies'][0]
    except Exception: continue
    df=pd.read_csv(isa_files(n,'s')[0],sep='\t',dtype=str,keep_default_na=False)
    fc=[c for c in df.columns if re.match(r'^"?Factor ?Value',c)]
    exp=sum((df[c].str.strip()!='').sum() for c in fc)
    got=0; lost=0
    for x in st['materials']['samples']:
        for fv in x['factorValues']:
            if 'value' in fv: got+=1
            else: lost+=1
    rows.append((n,len(df),len(fc),int(exp),got,lost))
r=pd.DataFrame(rows,columns=['osd','rows','n_factor_cols','table_nonblank_factor_cells','live_factor_values_with_value','live_factor_values_without_value'])
r['studies_with_loss']=r.live_factor_values_without_value>0
print(r.to_string(index=False))
