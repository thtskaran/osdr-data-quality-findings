import pandas as pd, re
d=pd.read_csv('data/OSD-178/OSD-178_metadata_E-GEOD-21059-ISA/s_OSD-178.txt',sep='\t',dtype=str)
cols=['Sample Name','Factor Value[Ionizing Radiation]','Factor Value[Radiation Distance]','Factor Value[Time of Sample Collection After Treatment]','Unit','Comment [Sample_description]']
x=d.iloc[:,[1,14,17,20,21,24]]; x.columns=['s','irr','dist','time','unit','desc']
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',120); pd.set_option('display.max_rows',500)
print(len(x)); print(x.to_string())
