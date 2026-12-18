import csv,glob
def rd(f): return list(csv.reader(open(f,encoding='utf-8',errors='replace'),delimiter='\t'))
def clean(x): return x.strip().strip('"')
i218=rd(glob.glob('data/OSD-218/*ISA/i_*.txt')[0]); i219=rd(glob.glob('data/OSD-219/*ISA/i_*.txt')[0])
D218={clean(r[0]):[clean(c) for c in r[1:]] for r in i218 if r}; D219={clean(r[0]):[clean(c) for c in r[1:]] for r in i219 if r}
for k in ['Study Title','Study Description','Study Public Release Date','Study Submission Date','Comment[Data Source Accession]','Study Factor Name','Study Publication Title','Comment[Study Grant Number]','Study Person Last Name','Study Assay Technology Platform','Study Identifier']:
    a=D218.get(k); b=D219.get(k); print(k,'| SAME' if a==b else '| DIFFERENT','\n   218:',(str(a)[:160]),'\n   219:',(str(b)[:160]))
s218=rd(glob.glob('data/OSD-218/*ISA/s_*.txt')[0]); s219=rd(glob.glob('data/OSD-219/*ISA/s_*.txt')[0])
print('\nsample tables: 218',len(s218)-1,'rows, cols',len(s218[0]),'; 219',len(s219)-1,'rows, cols',len(s219[0]))
print('218 header:',[c for c in s218[0] if not c.startswith('Term')][:14]); print('219 header:',[clean(c) for c in s219[0] if not clean(c).startswith('Term')][:14])
n218={clean(r[1]) for r in s218[1:]}; n219={clean(r[1]) for r in s219[1:]}; print('Sample Name sets equal:',n218==n219,len(n218&n219))
# source names
print('218 Source names sample:',[clean(r[0]) for r in s218[1:4]],' 219:',[clean(r[0]) for r in s219[1:4]])
f218={clean(r[1]):(r[0],) for r in s218[1:]}
