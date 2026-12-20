import pandas as pd, glob, sys
d="data/OSD-702/OSD-702_metadata_OSD-702-ISA/"
s=pd.read_csv(d+"s_OSD-702.txt",sep="\t",dtype=str)
cols=["Source Name","Sample Name","Characteristics[Material Type]","Factor Value[Spaceflight]","Characteristics[sex]","Characteristics[duration]","Parameter Value[Carcass Weight]","Parameter Value[Age at Euthanasia]","Parameter Value[Tissue Weight]"]
print(s[cols].to_string())
