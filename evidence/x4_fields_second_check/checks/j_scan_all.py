import sys,glob,re,csv
sys.path.insert(0,'<project>/research_notes/NASA record verification/x4_fields_second_check/checks')
from isa import *
out={}
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=int(d.split('-')[-1])
    for f in isa_files(n,'s'):
        h=open(f,encoding='utf-8-sig').readline().rstrip('\n').split('\t')
        sp=[c for c in h if re.search(r'\s\[',c)]
        if sp: out.setdefault(n,[]).extend(sp)
print(len(out),'studies with space-before-bracket headings in the sample (s_) table')
for n,v in sorted(out.items()): print(n,v)
# also assay tables
out2={}
for d in sorted(glob.glob(ROOT+'/data/OSD-*')):
    n=int(d.split('-')[-1])
    for f in isa_files(n,'a'):
        h=open(f,encoding='utf-8-sig').readline().rstrip('\n').split('\t')
        sp=[c for c in h if re.search(r'\s\[',c)]
        if sp: out2.setdefault(n,set()).update(sp)
print(len(out2),'studies with space-before-bracket in assay tables:',sorted(out2))
